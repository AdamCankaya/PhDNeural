"""One serializable transition per Contents CAS. Missing ownership is a veto."""
from __future__ import annotations

import base64
import copy
import datetime as dt
import json
import re
import urllib.error
import urllib.request

DEFAULTS = dict(concurrent=2, minutes=30, retries=1, depth=3, daily=8, repeats=2,
                failures=3, units=8, context_bytes=64000, result_bytes=12000)


class Conflict(RuntimeError):
    pass


class Denied(RuntimeError):
    pass


def initial_state():
    return {"version": 1, "disabled": True, "requests": {}, "owners": {}, "generation": 0, "sessions": []}


class MemoryStore:
    def __init__(self):
        self.state = initial_state()

    def read(self):
        return copy.deepcopy(self.state), self.state["generation"]

    def write(self, state, revision):
        if revision != self.state["generation"]:
            raise Conflict("ownership changed")
        self.state = copy.deepcopy(state)


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise Denied("redirect refused")


class GitHubStore:
    """The separate private ledger repo must be initialized by the investigator."""
    url = "https://api.github.com/repos/AdamCankaya/basil-dispatch-ledger"
    path = "/contents/agent-dispatch/state.json"

    def __init__(self, token):
        if not token:
            raise Denied("ledger unavailable")
        self.token = token

    def _api(self, path, data=None):
        req = urllib.request.Request(
            self.url + path, method="PUT" if data else "GET",
            data=json.dumps(data).encode() if data else None,
            headers={"Authorization": "Bearer " + self.token, "Content-Type": "application/json"})
        try:
            with urllib.request.build_opener(NoRedirect).open(req, timeout=15) as r:
                return json.load(r)
        except urllib.error.HTTPError as exc:
            if exc.code in (409, 422):
                raise Conflict("conditional write failed") from exc
            raise Denied("ledger unavailable") from exc

    def read(self):
        meta = self._api("")
        if meta["private"] is not True or meta["default_branch"] != "main":
            raise Denied("unsafe ledger repository")
        blob = self._api(self.path + "?ref=main")
        if blob["type"] != "file" or blob["encoding"] != "base64":
            raise Denied("ledger unavailable")
        return json.loads(base64.b64decode(blob["content"])), blob["sha"]

    def write(self, state, revision):
        payload = json.dumps(state, sort_keys=True, separators=(",", ":")).encode()
        if len(payload) > 900000:
            raise Denied("archive required")
        self._api(self.path, {"message": "BASIL dispatch transition", "branch": "main",
                              "sha": revision, "content": base64.b64encode(payload).decode()})


def require(ok):
    if not ok:
        raise Denied("dispatch precondition failed")


def now():
    return int(dt.datetime.now(dt.timezone.utc).timestamp())


class Ledger:
    def __init__(self, store, limits=None, clock=now):
        self.store, self.clock = store, clock
        self.limits = dict(DEFAULTS if limits is None else limits)
        require(self.limits.keys() == DEFAULTS.keys())
        for k, v in self.limits.items():
            require(type(v) is int and (0 if k == "retries" else 1) <= v <= DEFAULTS[k])

    def read(self):
        state, rev = self.store.read()
        require(state.keys() == initial_state().keys() and state["version"] == 1)
        require(type(state["disabled"]) is bool and type(state["generation"]) is int)
        require(isinstance(state["owners"], dict) and isinstance(state["requests"], dict))
        return state, rev

    def save(self, state, rev):
        state["generation"] += 1
        self.store.write(state, rev)

    def local(self, role, actor, session, operation, *, require_enabled=False):
        # Actor/role binding is checked in the restricted workflow, never in issue text.
        s, rev = self.read()
        require(not require_enabled or not s["disabled"])
        require(re.fullmatch("0[1-7]", role) and actor and session)
        owner = s["owners"].get(role)
        if operation == "claim":
            require((owner is None or owner["kind"] == "released") and session not in s["sessions"])
            s["sessions"].append(session)
            s["owners"][role] = dict(kind="local", actor=actor, session=session, at=self.clock())
        elif operation in ("release", "renew"):
            require(owner and owner["kind"] == "local" and owner["actor"] == actor
                    and owner["session"] == session)
            owner.update(kind="released" if operation == "release" else "local", at=self.clock())
        else:
            raise Denied("unknown transition")
        self.save(s, rev)

    def start(self, q, run, *, retry=False):
        s, rev = self.read()
        t, limits = self.clock(), self.limits
        rid, role = q["request_id"], q["target"]
        jobs = s["requests"]
        # A GitHub run ID is the idempotency key for the whole ledger, not
        # merely for one request. Reusing it would make active() and finish()
        # ambiguous across otherwise distinct request records.
        valid_run = (isinstance(run, str)
                     and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}", run)
                     and not (run.isdecimal() and (run == "0" or run.startswith("0")))
                     and run not in {".", ".."})
        require(s["disabled"] is False and valid_run)
        require(all(a.get("run") != run for j in jobs.values()
                    for a in j.get("attempts", [])))
        require(s["owners"].get(role, {}).get("kind") == "released")
        active = [j for j in jobs.values() if j["status"] == "running"]
        require(len(active) < limits["concurrent"])
        for j in active:
            other = j["request"]
            require(other["target"] != role and q["branch"] != other["branch"]
                    and not set(q["scope"]).intersection(other["scope"]))
        require(q["minutes"] <= limits["minutes"] and q["retries"] <= limits["retries"])
        previous = jobs.get(rid)
        if retry:
            require(previous and previous["status"] == "transient" and previous["request"] == q
                    and len(previous["attempts"]) <= q["retries"] and previous["run"] != run)
        else:
            require(previous is None)
        today = [a for j in jobs.values() for a in j["attempts"] if a["start"] >= t - 86400]
        require(len(today) < min(limits["daily"], limits["units"]))
        require(sum(a["status"] in ("failed", "transient", "timeout") for a in today)
                < limits["failures"])
        same = sum(len([a for a in j["attempts"] if a["start"] >= t-86400])
                   for j in jobs.values() if j["request"]["target"] == role
                   and j["request"]["template"] == q["template"]
                   and j["request"]["reference"] == q["reference"])
        require(same < limits["repeats"])
        for key in q["dependencies"]:
            require(jobs.get(key, {}).get("status") == "complete")
        if q["parent"]:
            parent = jobs.get(q["parent"])
            require(limits["depth"] >= 2 and parent and parent["status"] == "complete")
            p = parent["request"]
            require(p["parent"] is None and p["continuation"] == "review" and
                    q["template"] == "review" and q["continuation"] == "none"
                    and (p["target"], p["requester"]) == (q["requester"], role)
                    and q["revision"] == p["revision"] and q["reference"] == p["reference"]
                    and parent.get("callback") == rid)
        entry = jobs.setdefault(rid, {"request": copy.deepcopy(q), "attempts": []})
        entry.update(status="running", run=run, deadline=t+60*q["minutes"], heartbeat=t)
        entry["attempts"].append(dict(start=t, status="running", run=run))
        s["owners"][role] = dict(kind="hosted", request=rid, run=run)
        self.save(s, rev)
        return entry

    def active(self, rid, run, *, cleanup=False):
        s, rev = self.read()
        e = s["requests"][rid]
        owner = s["owners"][e["request"]["target"]]
        require(e["run"] == run and e["status"] == "running"
                and owner == dict(kind="hosted", request=rid, run=run))
        if not cleanup:
            require(not s["disabled"] and self.clock() < e["deadline"])
        return s, rev, e

    def renew(self, rid, run):
        s, rev, entry = self.active(rid, run)
        entry["heartbeat"] = self.clock()  # Does not extend maximum lifetime.
        self.save(s, rev)

    def finish(self, rid, run, status, evidence, callback=None):
        s, rev, entry = self.active(rid, run, cleanup=True)
        t, q = self.clock(), entry["request"]
        require(status in {"complete", "failed", "blocked", "transient"})
        if t >= entry["deadline"]:
            status = "timeout"
        elif s["disabled"]:
            status = "blocked"
        if status == "complete":
            require(evidence["verified"] is True and set(evidence["files"]) <= set(q["scope"]))
            if q["template"] != "review":
                require(evidence["files"] == q["scope"] and evidence["pr"] > 0
                        and re.fullmatch("[a-f0-9]{40}", evidence["commit"]))
            if callback:
                require(q["continuation"] == "review" and not q["parent"])
                entry["callback"] = callback
        entry.update(status=status, completed=t, evidence=evidence)
        entry["attempts"][-1].update(status=status, end=t)
        s["owners"][q["target"]] = dict(kind="released", run=run, at=t)
        self.save(s, rev)
        return status

    def once(self, rid, run, key):
        # Reserve before external side effects. Ambiguous delivery requires inspection.
        s, rev = self.read()
        entry = s["requests"][rid]
        require(entry["run"] == run and key in {"started", "notice", "resume", "retry", "publication"})
        if key == "publication":
            require(entry["status"] == "running" and self.clock() < entry["deadline"])
        if key == "notice":
            require(entry["status"] != "running")
        if key in ("publication", "resume", "retry"):
            require(not s["disabled"])
        attempt = entry["attempts"][-1]
        require(key not in attempt)
        attempt[key] = self.clock()
        self.save(s, rev)

    def delivered(self, rid, run, kind, receipt):
        s, rev = self.read()
        entry = s["requests"][rid]
        require(entry["run"] == run and kind in ("notice", "resume", "retry"))
        attempt = entry["attempts"][-1]
        require(kind in attempt and kind + "_receipt" not in attempt)
        require(type(receipt) is int and receipt > 0)
        attempt[kind + "_receipt"] = receipt
        self.save(s, rev)

    def quarantine(self, rid, run):
        # Quarantine is deliberately not a release. A human must reconcile the ref and custody.
        s, rev, e = self.active(rid, run, cleanup=True)
        t = self.clock()
        e.update(status="interrupted", completed=t)
        e["attempts"][-1].update(status="interrupted", end=t)
        s["owners"][e["request"]["target"]]["kind"] = "hold"
        self.save(s, rev)
