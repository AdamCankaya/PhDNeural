"""Fail-closed checks for reported governance evidence. Never confers authority."""
from datetime import date
import re

SHA = re.compile(r"[0-9a-f]{40}")
ID = re.compile(r"GOV-\d{4}-\d{3}")
LINK = re.compile(r"https://github\.com/AdamCankaya/PhDNeural/(?:pull|issues)/\d+#issuecomment-\d+")
COMMIT = re.compile(r"https://github\.com/AdamCankaya/PhDNeural/commit/[0-9a-f]{40}")
REVIEW = re.compile(r"https://github\.com/AdamCankaya/PhDNeural/pull/\d+#(?:pullrequestreview|issuecomment)-\d+")
STATES = ("NOTIFIED", "RECEIVED", "REVIEWED", "IMPLEMENTATION_REQUIRED", "IMPLEMENTED",
          "VERIFICATION_PENDING", "VERIFIED", "BLOCKED", "NOT_APPLICABLE", "SUPERSEDED")
TEXT = ("title", "authority", "previous", "version", "requirements",
        "verification_required", "dependencies")
CHANGE = {*TEXT, "id", "revision", "effective", "approval", "source_pr", "status", "impact",
          "affected", "ack_required", "supersedes", "agents"}
ROW = {"id", "owner", "action", "notification", "ack", "revision", "implementation",
       "verification", "reviewer", "status", "dependency", "updated"}


def _date(value):
    try:
        return isinstance(value, str) and date.fromisoformat(value).isoformat() == value
    except ValueError:
        return False


def _text(value):
    return isinstance(value, str) and bool(value.strip()) and value == value.strip()


def _matches(pattern, value):
    return _text(value) and pattern.fullmatch(value) is not None


def _row_errors(row, change, where):
    issues = []
    status = row["status"]
    if status not in STATES:
        return [f"{where} invalid adoption status"]
    if row["owner"] != row["id"] or not _text(row["action"]) or not isinstance(row["dependency"], str):
        issues.append(f"{where} invalid owner, action or dependency")
    if not _date(row["updated"]) or str(row["updated"]) < str(change["effective"]):
        issues.append(f"{where} invalid update date")
    for key, pattern in (("notification", LINK), ("ack", LINK), ("implementation", COMMIT),
                         ("verification", REVIEW)):
        if row[key] is not None and not _matches(pattern, row[key]):
            issues.append(f"{where} invalid {key} evidence")
    if row["revision"] is not None and row["revision"] != change["revision"]:
        issues.append(f"{where} stale governance revision")
    if row["reviewer"] is not None:
        if not _text(row["reviewer"]) or row["reviewer"].casefold() in {
            row["id"], str(int(row["id"])), "self", "agent " + row["id"], "agent_" + row["id"]
        }:
            issues.append(f"{where} cannot self-certify")
    if row["ack"] and row["ack"] == row["notification"]:
        issues.append(f"{where} notice is not acknowledgement")
    if status in ("BLOCKED", "NOT_APPLICABLE"):
        if not _text(row["dependency"]):
            issues.append(f"{where} requires blocker or exclusion rationale")
        return issues
    if status == "SUPERSEDED":
        if change["status"] != "SUPERSEDED":
            issues.append(f"{where} cannot silently retire a requirement")
        return issues

    required = ["notification"]
    if status != "NOTIFIED" and change["ack_required"]:
        required.append("ack")
    if status not in ("NOTIFIED", "RECEIVED"):
        required.append("revision")
    if status in ("IMPLEMENTED", "VERIFICATION_PENDING", "VERIFIED"):
        required.append("implementation")
    if status == "VERIFIED":
        required.extend(("reviewer", "verification"))
        if row["verification"] in (row["ack"], row["notification"]):
            issues.append(f"{where} acceptance must be independent")
        if row["dependency"].strip():
            issues.append(f"{where} verification has an open dependency")
    if any(not row[k] for k in required):
        issues.append(f"{where} {status} lacks evidence")
    return issues


def validate(data: dict, ids: set[str]) -> list[str]:
    """Check evidence structure. An open adoption cycle is allowed."""
    if (not isinstance(data, dict) or set(data) != {"version", "changes"}
            or type(data["version"]) is not int or data["version"] != 1
            or not isinstance(data["changes"], list) or not data["changes"]):
        return ["expected a nonempty version 1 adoption register"]
    errors = []
    seen = {}
    retired = set()
    for change in data["changes"]:
        if not isinstance(change, dict) or set(change) - {"authority_review"} != CHANGE:
            errors.append("unexpected governance change schema")
            continue
        cid = change["id"]
        if not _matches(ID, cid) or cid in seen:
            errors.append("invalid or duplicate governance id")
            continue
        if any(not _text(change[field]) for field in TEXT) or change["version"] == change["previous"]:
            errors.append(f"{cid} missing metadata or unchanged version")
        if not _date(change["effective"]):
            errors.append(f"{cid} invalid effective date")
        if change["impact"] not in ("G0", "G1", "G2", "G3"):
            errors.append(f"{cid} unknown impact")
        if type(change["ack_required"]) is not bool or (
                change["impact"] != "G0" and not change["ack_required"]):
            errors.append(f"{cid} required acknowledgement disabled")
        if change["status"] not in ("OPEN", "COMPLETE", "SUPERSEDED"):
            errors.append(f"{cid} unknown status")
        if not _matches(SHA, change["revision"]) or change["revision"] == "0" * 40:
            errors.append(f"{cid} requires immutable full source revision")
        if type(change["source_pr"]) is not int or change["source_pr"] < 1:
            errors.append(f"{cid} invalid source PR")
        if not _matches(LINK, change["approval"]) or change["authority"] != "Investigator directive":
            errors.append(f"{cid} requires investigator authority and approval evidence")
        review = change.get("authority_review")
        if review is not None or change["status"] == "COMPLETE":
            if (not isinstance(review, dict) or set(review) != {"reviewer", "revision", "receipt"}
                    or not _text(review["reviewer"]) or review["reviewer"] not in ids
                    or review["reviewer"] == "04"
                    or review["revision"] != change["revision"]
                    or not _matches(REVIEW, review["receipt"])
                    or "#pullrequestreview-" not in review["receipt"]
                    or review["receipt"] == change["approval"]):
                errors.append(f"{cid} missing independent authority review")
        supersedes = change["supersedes"]
        if not isinstance(supersedes, list):
            errors.append(f"{cid} invalid supersession list")
            supersedes = []
        for old in supersedes:
            if old == cid:
                errors.append(f"{cid} cannot supersede itself")
            elif not _matches(ID, old) or old not in seen:
                errors.append(f"{cid} supersedes unknown change")
            elif old in retired or seen[old] != "SUPERSEDED":
                errors.append(f"{cid} ambiguous supersession")
            else:
                retired.add(old)
        seen[cid] = change["status"]
        affected = change["affected"]
        if (not isinstance(affected, list) or not affected or not isinstance(change["agents"], list)
                or any(not isinstance(i, str) or i not in ids for i in affected)
                or len(affected) != len(set(affected))):
            errors.append(f"{cid} invalid affected role set")
            continue
        completed = {"NOT_APPLICABLE", "VERIFIED"}
        if change["impact"] == "G0" and not change["ack_required"]:
            completed.add("NOTIFIED")
        rows = set()
        replies = set()
        for row in change["agents"]:
            if not isinstance(row, dict) or set(row) != ROW or row.get("id") not in affected:
                errors.append(f"{cid} malformed agent row")
                continue
            agent = row["id"]
            if agent in rows:
                errors.append(f"{cid} duplicate agent id")
            if row["reviewer"] is not None and (
                    not _text(row["reviewer"]) or row["reviewer"] not in ids):
                errors.append(f"{cid} reviewer must identify a registered peer")
            rows.add(agent)
            errors.extend(_row_errors(row, change, f"{cid} agent {agent}"))
            if _text(row["ack"]):
                if row["ack"] in replies:
                    errors.append(f"{cid} reused acknowledgement")
                replies.add(row["ack"])
            if change["status"] == "COMPLETE" and row["status"] not in completed:
                errors.append(f"{cid} cannot complete with outstanding evidence")
        if rows != set(affected):
            errors.append(f"{cid} missing affected agent rows")
    if {k for k, value in seen.items() if value == "SUPERSEDED"} != retired:
        errors.append("missing superseding change")
    return sorted(set(errors))


def pending(data: dict) -> list[str]:
    return sorted(f"{c['id']} agent {a['id']}: {a['status']}"
                  for c in data["changes"] if c["status"] == "OPEN"
                  for a in c["agents"] if a["status"] not in ("VERIFIED", "NOT_APPLICABLE"))


def plan(change, row, *, active, restored, released, eligible, dispatch_enabled, existing):
    """Read-only advice. The external dispatcher must acquire custody and enforce policy."""
    key = (change["id"], change["revision"], row["id"])
    if change["status"] != "OPEN" or row["status"] in ("VERIFIED", "NOT_APPLICABLE", "SUPERSEDED"):
        return "NO_ACTION"
    if change["impact"] == "G3":
        return "SUSPEND_AFFECTED_AND_ESCALATE"
    if row["status"] in ("IMPLEMENTED", "VERIFICATION_PENDING"):
        return "CHECK_EVIDENCE"
    if active is not False:
        return "REVIEW_REQUEST" if active is True and restored is True else "RESTORE_BEFORE_WORK"
    if key in existing:
        return "ALREADY_QUEUED"
    if not (released is True and eligible is True and dispatch_enabled is True):
        return "HOLD_FOR_RESUMPTION"
    return "REQUEST_BOUNDED_REVIEW"
