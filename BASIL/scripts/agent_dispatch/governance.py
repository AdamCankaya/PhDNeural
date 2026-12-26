"""Evidence-only delivery and signed, owner-originated receipts. No model or post."""
import hashlib
import json
import re
import uuid
from pathlib import Path

from .authority import REPO
from .core import parse
from .ledger import require
from .policy import AGENTS, recover

DELIVERY = "governance-delivery"
RECEIPT = "governance-receipt"
BASE = f"https://github.com/{REPO}/pull/"


def check_payload(q, actor, principals, sha):
    require(type(q) is dict and q["kind"] in (DELIVERY, RECEIPT))
    receipt = q["kind"] == RECEIPT
    keys = {"version", "kind", "role", "governance_id", "revision", "source_pr", "notice"}
    require(set(q) == (keys | {"session", "reply"} if receipt else keys))
    require(q["version"] == "1.0" and q["role"] in AGENTS)
    require(re.fullmatch(r"GOV-[0-9]{4}-[0-9]{3}", q["governance_id"]))
    for value in (sha, q["revision"]):
        require(re.fullmatch(r"[0-9a-f]{40}", value))
    for field in ("source_pr", "notice", "reply") if receipt else ("source_pr", "notice"):
        require(type(q[field]) is int and 0 < q[field] < 2**63)
    require(set(principals.values()) >= {"04", q["role"]})
    require(len(principals) == len(set(principals.values())))
    require(principals.get(actor) == (q["role"] if receipt else "04"))
    if receipt:
        session = uuid.UUID(q["session"])
        require(session.version == 4 and str(session) == q["session"])
        require(q["reply"] != q["notice"])
    else:
        require(q["role"] != "04")


def one(items):
    require(len(items) == 1)
    return items[0]


def check_owner(registry, role):
    entry = one([r for r in registry["roles"] if r["id"] == role])
    require(entry["registration"] in ("Existing role", "Accepted registration")
            and entry.get("automation_eligible") is True)


def records(root, q, registry):
    root = Path(root).resolve()
    role = q["role"]
    ids = [row["id"] for row in registry["roles"]]
    require(len(ids) == len(set(ids)))
    docs = recover(root, {"target": role}, registry)
    if role != "04":
        recover(root, {"target": "04"}, registry)
    for name in ("GOVERNANCE_CHANGE_PROTOCOL.md", "GOVERNANCE_ADOPTION_REGISTER.md",
                 "governance_adoption.json"):
        path = root / "BASIL/docs/agents" / name
        require(path.resolve() == path and path.is_file() and path.stat().st_size <= 500_000)
        text = path.read_text(encoding="utf8")
        require(text.strip() and "<<<<<<<" not in text and ">>>>>>>" not in text)
        docs[name] = text
    book = parse(docs["governance_adoption.json"], 500_000)
    require(type(book["version"]) is int and book["version"] == 1)
    change = one([c for c in book["changes"] if c["id"] == q["governance_id"]])
    require(change["status"] == "OPEN" and change["ack_required"] is True)
    require(not any(change["id"] in c.get("supersedes", []) for c in book["changes"]))
    require(change["revision"] == q["revision"] and change["source_pr"] == q["source_pr"])
    require(type(change["affected"]) is list and change["affected"].count(role) == 1)
    row = one([a for a in change["agents"] if a["id"] == role])
    require(row["owner"] == role and row["status"] == "NOTIFIED" and row["ack"] is None)
    require(row["notification"] == f"{BASE}{q['source_pr']}#issuecomment-{q['notice']}")
    return hashlib.sha256(json.dumps([registry, docs], sort_keys=True).encode()).hexdigest()


def comment(send, number, pr, author):
    obj = send(f"/issues/comments/{number}")
    require(obj["id"] == number and str(obj["user"]["id"]) == author)
    require(obj["issue_url"] == f"https://api.github.com/repos/{REPO}/issues/{pr}")
    require(obj["html_url"] == f"{BASE}{pr}#issuecomment-{number}")
    require(isinstance(obj["body"], str) and 0 < len(obj["body"]) <= 65536)
    return obj["body"].splitlines()


def field(lines, name):
    return one([line[len(name)+1:] for line in lines if line.startswith(name + "=")])


def evidence(q, principals, actor, send):
    """Only inspect metadata and literal fields. Never copy comment prose into a prompt."""
    pr = q["source_pr"]
    obj = send(f"/pulls/{pr}")
    require(obj["merged"] is True and obj["base"]["repo"]["full_name"] == REPO
            and obj["base"]["ref"] == "main" and obj["merge_commit_sha"] == q["revision"])
    coordinator = one([a for a, role in principals.items() if role == "04"])
    notice = comment(send, q["notice"], pr, coordinator)
    require(re.fullmatch(r"\[BASIL-CONTINUITY\] FROM=04 TO=ALL TYPE=GOVERNANCE_CHANGE"
                         r"( REPLY_TO=[1-9][0-9]*)?", notice[0]))
    require(field(notice, "GOVERNANCE_ID").split(" · ")[0] == q["governance_id"])
    require(field(notice, "REVISION") == q["revision"])
    if q["kind"] == DELIVERY:
        return "NOTICE_INDEXED"
    reply = comment(send, q["reply"], pr, actor)
    require(field(reply, "GOVERNANCE_ID") == q["governance_id"])
    require(field(reply, "AUTHORITATIVE_REVISION") == q["revision"])
    status = field(reply, "STATUS")
    require(status in ("RECEIVED", "BLOCKED"))
    kind = "ACK" if status == "RECEIVED" else "BLOCKER"
    require(reply[0] == f"[BASIL-CONTINUITY] AGENT={q['role']} TYPE={kind} REPLY_TO={q['notice']}")
    require(field(reply, "AGENT_ID").split(" ")[0] == q["role"])
    return status


def process(root, payload, actor, principals, sha, registry, ledger, run, send):
    """Commit a single signed-request observation without transferring custody."""
    q = payload
    check_payload(q, actor, principals, sha)
    state, rev = ledger.read()
    now, limits = ledger.clock(), ledger.limits
    require(not state["disabled"])
    role = q["role"]
    owner = state["owners"].get(role, {})
    if q["kind"] == DELIVERY:
        require(owner.get("kind") == "released" and principals.get(owner.get("actor")) == role
                and owner["session"] in state["sessions"])
    else:
        require(owner.get("kind") == "local" and owner["actor"] == actor
                and owner["session"] == q["session"] and q["session"] in state["sessions"]
                and 0 <= now - owner["at"] <= 900)
    key = f"{q['kind']}:{q['governance_id']}:{role}"
    jobs = state["requests"]
    require(key not in jobs and not any(j["run"] == run for j in jobs.values()))
    active = [j for j in jobs.values() if j["status"] == "running"]
    require(len(active) < limits["concurrent"] and all(j["request"]["target"] != role for j in active))
    today = [a for j in jobs.values() for a in j["attempts"] if a["start"] >= now - 86400]
    require(len(today) < min(limits["daily"], limits["units"]))
    require(sum(a["status"] in ("failed", "transient", "timeout") for a in today) < limits["failures"])
    digest = records(root, q, registry)
    status = evidence(q, principals, actor, send)
    require(send("/git/ref/heads/main")["object"]["sha"] == sha)
    end = ledger.clock()
    require(0 <= end - now < min(300, limits["minutes"] * 60))
    if q["kind"] == RECEIPT:
        require(end - owner["at"] <= 900)
    record = dict(status=status, actor=actor, role=role, governance_id=q["governance_id"],
                  source_pr=q["source_pr"], notice=q["notice"], reply=q.get("reply"),
                  revision=q["revision"], checkout=sha, records_sha256=digest, run=run)
    # Never a completed engineering job, an authorizing dependency or a callback.
    jobs[key] = dict(request=dict(target=role, template=q["kind"], reference=q["source_pr"],
                                  revision=sha, scope=[]), run=run, status="recorded",
                     attempts=[dict(start=now, end=end, status="recorded", run=run)], evidence=record)
    ledger.save(state, rev)
    # GitHub refs and a separate private ledger cannot share one transaction.
    # Preserve the pinned historical observation but never report stale success.
    require(send("/git/ref/heads/main")["object"]["sha"] == sha)
    return record
