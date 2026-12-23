"""Trusted workflow stages. Run as a module from the pinned checkout only."""
import base64
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import urllib.error
import urllib.request
import uuid

from . import governance
from .authority import approval, authenticate
from .core import check_output, context, parse, resume
from .ledger import DEFAULTS, GitHubStore, Ledger, NoRedirect, require
from .patch import publish
from .policy import validate

REPO = "AdamCankaya/PhDNeural"
API = "https://api.github.com/repos/" + REPO
ROOT = Path(__file__).resolve().parents[3]
ENV = os.environ
ROLES = {"01": "A", "02": "B", "03": "C", "04": "INTEGRATION",
         "05": "SCIENTIFIC_REVIEW", "06": "SCHOLARSHIP", "07": "RESEARCH_GOVERNANCE"}


def send(path, data=None):
    req = urllib.request.Request(API + path, headers={
        "Authorization": "Bearer " + ENV["GH_TOKEN"], "Content-Type": "application/json",
        "X-GitHub-Api-Version": "2026-03-10"},
        data=json.dumps(data).encode() if data else None)
    with urllib.request.build_opener(NoRedirect).open(req, timeout=15) as res:
        buf = res.read(8_000_001)
        require(len(buf) <= 8_000_000)
        return json.loads(buf) if buf else {}


def emit(key, value):
    require(re.fullmatch(r"[a-z]+", key) and re.fullmatch(r"[a-zA-Z0-9_=/+.-]+", str(value)))
    with open(ENV["GITHUB_OUTPUT"], "a", encoding="utf8") as fd:
        fd.write(f"{key}={value}\n")


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def trusted(env):
    sha = env["GITHUB_SHA"]
    require(env["GITHUB_REPOSITORY"] == REPO and env["GITHUB_REF"] == "refs/heads/main")
    require(env["GITHUB_EVENT_NAME"] == "workflow_dispatch"
            and env["GITHUB_RUN_ATTEMPT"] == "1" and env["GITHUB_ACTOR"] == env["GITHUB_TRIGGERING_ACTOR"])
    require(env["GITHUB_WORKFLOW_REF"] == REPO + "/.github/workflows/basil-agent-dispatch.yml@refs/heads/main")
    require(re.fullmatch("[0-9a-f]{40}", sha) and sha == env["APPROVED_SHA"])
    require(env["PHASE"] in ("3", "4", "5") and env["ENABLED"] == "true")
    return sha


def registry():
    path = "BASIL/docs/agents/agent_registry.json"
    require(git("ls-files", "--error-unmatch", path) == path and (ROOT / path).resolve() == ROOT / path)
    return parse((ROOT / path).read_text(encoding="utf8"), 100000)


def updates(q):
    # Text is never copied to the model or used as policy. Fetch only a fixed repository.
    out = {}
    require(q["reference"] in (492, 519, 520, 521, 522, 523, 533, 534))
    for n in sorted({520, 492, q["reference"]}):
        obj = send(f"/issues/{n}")
        require(obj["comments"] <= 2000)
        ids = []
        for page in range(1, (obj["comments"]+99)//100 + 1):
            rows = send(f"/issues/{n}/comments?per_page=100&page={page}")
            ids.extend(int(x["id"]) for x in rows)
        require(len(set(ids)) == obj["comments"])
        out[n] = {"open": obj["state"] == "open", "count": len(ids), "latest": max(ids, default=0)}
        if "pull_request" in obj:
            head = send(f"/pulls/{n}")["head"]["sha"]
            require(re.fullmatch("[0-9a-f]{40}", head))
            out[n]["head"] = head
    require(out[520]["open"] and out[492]["open"])
    return out


def identify(operation, raw, actor, principals, state):
    if operation in ("resume", "retry"):
        require(actor == "41898282" and ENV["GITHUB_ACTOR"] == "github-actions[bot]")
        require(set(raw) == {"id"})
        parent = state["requests"][raw["id"]]
        require(parent["attempts"][-1].get(operation + "_receipt") == int(ENV["GITHUB_RUN_ID"]))
        if operation == "resume":
            q = resume(parent)
        else:
            require(parent["status"] == "transient")
            q = parent["request"]
        # Only an already reserved one-shot continuation of a validated job.
        return q, {actor: q["requester"]}
    require(operation == "request" and raw["parent"] is None and actor != "41898282")
    return raw, principals


def admit(ledger, sha, run):
    op = ENV["OPERATION"]
    body = parse(ENV["REQUEST"])
    actor = ENV["GITHUB_ACTOR_ID"]
    policy = approval(int(ENV["PHASE"]))
    principals = {a: p["role"] for a, p in policy["principals"].items()}
    require(len(set(principals.values())) == len(principals) and
            all(re.fullmatch("[1-9][0-9]*", a) and r in ROLES for a, r in principals.items()))
    require(git("rev-parse", "HEAD") == sha and not git("status", "--porcelain"))
    require(send("/git/ref/heads/main")["object"]["sha"] == sha)
    receipts_only = policy.get("governance_receipts") is True
    if receipts_only:
        require(op in {"request", "claim", "renew", "release"})
    if op == "reconcile":
        require(actor in principals and set(body) == {"id"})
        previous = ledger.read()[0]["requests"][body["id"]]
        require(principals[actor] == previous["request"]["target"])
        remote = send("/actions/runs/" + previous["run"])
        require(remote["status"] == "completed" and remote["head_sha"] == previous["request"]["revision"])
        ledger.quarantine(body["id"], previous["run"])
        print("DISPATCH_BLOCKED. Hold retained for independent recovery.")
        return
    if op not in ("resume", "retry"):
        body = authenticate(op, actor, sha, body, policy)
    if op == "request" and receipts_only:
        require(type(body) is dict and "kind" in body)
    if op == "request" and "kind" in body:
        # Deliberately terminate in the read-only admission job without emitting
        # rid or packet. No model, public comment, publication or continuation.
        require(policy.get("governance_receipts") is True)
        receipt = governance.process(ROOT, body, actor, principals, sha, registry(), ledger, run, send)
        print("Governance evidence recorded:", receipt["status"])
        return
    if op in ("claim", "renew", "release"):
        if receipts_only:
            require("session" in body and uuid.UUID(body["session"]).version == 4)
            governance.check_owner(registry(), principals[actor])
        if op == "release":
            require(body.pop("custody", None) == "all-workspaces-stopped-and-published")
        require(set(body) == {"session"} and str(uuid.UUID(body["session"])) == body["session"])
        ledger.local(principals[actor], actor, body["session"], op, require_enabled=receipts_only)
        print("OWNERSHIP_RELEASED" if op == "release" else "Local ownership transition recorded.")
        return
    q, auth = identify(op, body, actor, principals, ledger.read()[0])
    reg = registry()
    level = validate(q, actor, auth, sha, reg)
    phase = int(ENV["PHASE"])
    require(level == 1 or (phase >= 4 and q["target"] in policy["writers"]))
    require(phase >= 5 or (op == "request" and q["continuation"] == "none" and not q["retries"]))
    require(ENV["MODEL"] in ("gpt-5.4-mini", "gpt-5.4"))
    metadata = updates(q)
    if q["parent"]:
        metadata["parent"] = ledger.read()[0]["requests"][q["parent"]]["evidence"]
    _, prompt = context(ROOT, q, actor, auth, sha, reg, metadata, ledger.limits)
    print("DISPATCH_REQUEST", q["request_id"])
    ledger.start(q, run, retry=op == "retry")
    print("DISPATCH_ACCEPTED DISPATCH_STARTED", q["request_id"])
    emit("rid", q["request_id"])
    emit("minutes", q["minutes"])
    emit("level", level)
    emit("packet", base64.b64encode(prompt.encode()).decode())
    emit("request", base64.b64encode(json.dumps(q).encode()).decode())
    emit("model", ENV["MODEL"])


def verify(sha):
    q = parse(base64.b64decode(ENV["ADMITTED"], validate=True).decode())
    require(git("rev-parse", "HEAD") == sha)
    level = validate(q, "admitted", {"admitted": q["requester"]}, sha, registry())
    result = check_output(ROOT, q, ENV["RESPONSE"], level)
    emit("decision", result["summary"] if result else "blocked")


def complete(ledger, sha, run, rid):
    _, _, entry = ledger.active(rid, run)
    q = entry["request"]
    require(git("rev-parse", "HEAD") == sha and q["revision"] == sha)
    level = validate(q, "admitted", {"admitted": q["requester"]}, sha, registry())
    require(level == 1 or int(ENV["PHASE"]) >= 4)
    decision = ENV["DECISION"]
    status = "failed"
    evidence = dict(verified=False, files=[], verification="verification-failed")
    if ENV["VERIFIED"] == "success":
        raw = json.dumps({"request_id": rid, "decision": decision})
        result = check_output(ROOT, q, raw, level)
        if result is None:
            status = "blocked"
            evidence["verification"] = "role-review-blocked"
        else:
            try:
                current = send("/git/ref/heads/main")["object"]["sha"]
            except urllib.error.HTTPError as exc:
                # Retry only deterministic pre-publication transient failures.
                if exc.code not in (502, 503, 504):
                    raise
                status = "transient"
            else:
                require(current == sha)
                ledger.renew(rid, run)
                if level == 2:
                    ledger.once(rid, run, "publication")
                    evidence.update(publish(q, result, REPO, ENV["PR_TOKEN"]))
                evidence.update(verified=True, files=list(result["files"]),
                                verification="dispatch-suite-and-scope", decision=decision)
                status = "complete"
    callback = str(uuid.uuid4()) if q["continuation"] == "review" else None
    final = ledger.finish(rid, run, status, evidence, callback)
    emit("outcome", final)
    if final == "complete" and callback:
        emit("chain", "resume")
    if final == "transient" and len(entry["attempts"]) <= q["retries"]:
        emit("chain", "retry")
    if final != "complete":
        print("Dispatch stopped without acceptance.")
        raise SystemExit(1)


def notify(ledger, rid, run):
    entry = ledger.read()[0]["requests"][rid]
    require(entry["run"] == run)
    q = entry["request"]
    status = entry["status"]
    if status == "running":
        ledger.quarantine(rid, run)
        status = "interrupted"
    evidence = entry.get("evidence", {})
    kind = {"complete": "DISPATCH_COMPLETE", "failed": "DISPATCH_FAILED",
            "transient": "DISPATCH_FAILED", "timeout": "DISPATCH_FAILED"}.get(status, "DISPATCH_BLOCKED")
    run_url = f"https://github.com/{REPO}/actions/runs/{run}"
    source, dest = ROLES[q["target"]], ROLES[q["requester"]]
    note = f"[BRCA-COORDINATION] FROM={source} TO={dest} TYPE={kind} MILESTONE=A1-E5\n"
    note += f"STATUS=PROVISIONAL VERSION=1.0.0 REQUEST_ID={rid} COMMIT={q['revision']}\n"
    note += f"EVIDENCE={run_url} STATE={status} CHECK={evidence.get('verification','inspect-lease')}"
    if evidence.get("pr"):
        note += f" PR=#{int(evidence['pr'])}"
    if evidence.get("decision"):
        note += " DECISION=" + evidence["decision"]
    note += "\nACTION=Inspect execution evidence and lease before resuming. P0 applies. No research authorization."
    ledger.once(rid, run, "notice")
    response = send("/issues/520/comments", {"body": note})
    ledger.delivered(rid, run, "notice", response["id"])


def chain(ledger, rid, run):
    op = ENV["CHAIN"]
    require(ENV["PHASE"] == "5" and op in ("resume", "retry"))
    entry = ledger.read()[0]["requests"][rid]
    require((op == "resume" and entry.get("callback") and entry["status"] == "complete")
            or (op == "retry" and entry["status"] == "transient"))
    ledger.once(rid, run, op)
    result = send("/actions/workflows/basil-agent-dispatch.yml/dispatches",
         {"ref": "main", "inputs": {"operation": op, "request": json.dumps({"id": rid})}})
    ledger.delivered(rid, run, op, result["workflow_run_id"])
    print("RESUME_REQUEST" if op == "resume" else "DISPATCH_REQUEST", rid)


def main(stage):
    sha = trusted(ENV)
    if stage != "admit":
        require(not approval(int(ENV["PHASE"])).get("governance_receipts"))
    run = ENV["GITHUB_RUN_ID"]
    require(run.isdecimal())
    if stage == "verify":
        return verify(sha)
    limits = parse(ENV["LIMITS"]) if ENV.get("LIMITS") else DEFAULTS
    ledger = Ledger(GitHubStore(ENV["LEDGER_TOKEN"]), limits)
    if stage == "admit":
        return admit(ledger, sha, run)
    rid = ENV["RID"]
    if stage == "notify":
        return notify(ledger, rid, run)
    if stage == "chain":
        return chain(ledger, rid, run)
    require(stage == "complete")
    complete(ledger, sha, run, rid)


if __name__ == "__main__":
    try:
        main(sys.argv[1])
    except Exception:
        # Log neither payloads nor responses, URLs with credentials, prompts or tracebacks.
        print("DISPATCH_BLOCKED. Check role registration, revision, owner, budget, evidence and run state.")
        sys.exit(1)
