"""Offline governance evidence checks and deterministic, read-only notification plans."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import subprocess
import sys

# Resolve only reviewed, adjacent modules, even when invoked with -I.
sys.path.insert(0, str(Path(__file__).resolve().parent))
import governance_drift as drift
import governance_lifecycle as lifecycle
import governance_transfer as transfer
from validate_agent_continuity import validate as continuity

DOCS = Path("BASIL/docs/agents")
LEDGER = DOCS / "governance_adoption.json"
REPORT = DOCS / "GOVERNANCE_ADOPTION_REGISTER.md"
REPO = "https://github.com/AdamCankaya/PhDNeural"
REQUIRED = ("GOVERNANCE_CHANGE_PROTOCOL.md", "GOVERNANCE_CHANGELOG.md",
            "templates/GOVERNANCE_CHANGE_TEMPLATE.md", "templates/GOVERNANCE_ACK_TEMPLATE.md",
            "templates/GOVERNANCE_ADOPTION_REPORT.md")


def unique(pairs):
    result = {}
    for k, v in pairs:
        if k in result:
            raise ValueError("duplicate JSON field")
        result[k] = v
    return result


def read(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)


def git(root, *args):
    return subprocess.check_output(["git", *args], cwd=root, encoding="utf-8").strip()


def receipt_errors(root, data, base):
    """Use only separately reviewed evidence already present on the trusted base.

    The live reviewer, identity and scope must be confirmed outside this offline tool.
    Never accept a name, link or a receipt submitted in the same candidate.
    """
    required = transfer.required_reviews(data)
    if not required:
        return []
    path = (DOCS / "review_receipts.json").as_posix()
    if not git(root, "ls-tree", "--name-only", base, "--", path):
        return ["independent reviewer receipts absent from trusted base"]
    records = json.loads(git(root, "show", base + ":" + path), object_pairs_hook=unique)
    return transfer.match_reviews(required, records)


def transfer_history_errors(root, data, base):
    """Prevent silent deletion, reuse of a retired transfer or a fictional predecessor."""
    path = DOCS / "governance_transfer.json"
    known = git(root, "ls-tree", "--name-only", base, "--", path.as_posix())
    if not (root / path).exists():
        return ["governance transfer cannot be removed to restore a previous owner"] if known else []
    candidate = read(root / path)
    if not isinstance(candidate, dict):
        return ["invalid governance transfer record"]
    prior_id, prior_owner = "GOV-2026-002", "04"
    if known:
        prior = json.loads(git(root, "show", base + ":" + path.as_posix()), object_pairs_hook=unique)
        if prior == candidate:
            return []
        prior_id, prior_owner = prior["change_id"], prior["owner"]
        if candidate.get("effective_utc", "") <= prior["effective_utc"]:
            return ["governance transfer must advance the effective time"]
    change = next((c for c in data["changes"] if c["id"] == candidate.get("change_id")), None)
    if (candidate.get("previous_owner") != prior_owner or not change
            or prior_id not in change["supersedes"] or change["id"] == prior_id):
        return ["governance transfer must supersede the effective assignment from the trusted base"]
    return []


def history_errors(root, data, base):
    errors = []
    if not lifecycle.SHA.fullmatch(base):
        return ["comparison base must be a full Git commit"]
    known = git(root, "ls-tree", "--name-only", base, "--", LEDGER.as_posix())
    if known:
        old = json.loads(git(root, "show", base + ":" + LEDGER.as_posix()), object_pairs_hook=unique)
        changes = {c["id"]: c for c in data["changes"]}
        for prior in old["changes"]:
            c = changes.get(prior["id"])
            if not c or any(c[k] != v for k, v in prior.items() if k not in ("agents", "status", "dependencies")):
                errors.append("previous decision removed or rewritten, append a superseding change")
                continue
            if prior["status"] == "SUPERSEDED" and c["status"] != "SUPERSEDED":
                errors.append("superseded decision reactivated")
            by_id = {row["id"]: row for row in c["agents"]}
            for row in prior["agents"]:
                latest = by_id[row["id"]]
                if latest["updated"] < row["updated"]:
                    errors.append("backdated adoption record")
                for key in ("notification", "ack", "implementation", "verification"):
                    if row[key] and not latest[key]:
                        errors.append("historical evidence removed")
    for c in data["changes"]:
        if c["status"] != "COMPLETE":
            continue
        if not known or not any(
            item["id"] == c["id"] and item["revision"] == c["revision"]
            and item.get("authority_review") == c["authority_review"]
            and item["approval"] == c["approval"] and item["agents"] == c["agents"]
            for item in old["changes"]
        ):
            errors.append("authority review and final role evidence must be recorded on the trusted base before closeout")
    return errors


def render(data, roles):
    def link(value, label):
        return f"[{label}]({value})" if value else "—"

    def cell(value):
        return " ".join(value.split()).replace("|", "&#124;")

    lines = ["# Governance adoption register", "",
             "Generated from [the evidence ledger](governance_adoption.json). "
             "Use the [protocol](GOVERNANCE_CHANGE_PROTOCOL.md) and [change history](GOVERNANCE_CHANGELOG.md). "
             "An empty evidence field means no evidence is recorded. A reported status cannot authorize research.",
             "", "## Investigator view", "",
             "| Change | Impact | Status | " + " | ".join(roles) + " |",
             "|---|---|---|" + "---|" * len(roles)]
    for c in data["changes"]:
        states = {a["id"]: a["status"] for a in c["agents"]}
        lines.append("| " + " | ".join([c["id"], c["impact"], c["status"],
                                         *(states.get(i, "Outside scope") for i in roles)]) + " |")
    for c in data["changes"]:
        rev = c["revision"]
        lines += ["", f"## {c['id']} · {cell(c['title'])}", "",
                  f"Effective {c['effective']} · {cell(c['version'])} · "
                  f"[Baseline {rev}]({REPO}/commit/{rev}) · "
                  f"[#{c['source_pr']}]({REPO}/pull/{c['source_pr']}) · "
                  + link(c["approval"], "Reported authority reference"),
                  (link(c["authority_review"]["receipt"], "Independent authority review")
                   if c.get("authority_review") else "Independent authority review pending."), "",
                  cell(c["requirements"]), "", cell(c["dependencies"]), "",
                  "| Owner and permanent title | Required action | Status | Notice | Reply | Implementation | Independent check | Dependency | Updated |",
                  "|---|---|---|---|---|---|---|---|---|"]
        for a in c["agents"]:
            lines.append("| " + " | ".join([
                cell(roles[a["owner"]]), cell(a["action"]), a["status"],
                link(a["notification"], "Notice"), link(a["ack"], "Response"),
                link(a["implementation"], (a["implementation"] or "").split("/")[-1][:9]),
                link(a["verification"], cell(a["reviewer"] or "Review")),
                cell(a["dependency"]) or "—", a["updated"]]) + " |")
    return "\n".join(lines) + "\n"


def evaluate(root, *, base=None, write=False):
    for name in (*REQUIRED, "agent_registry.json", LEDGER.name):
        path = root / DOCS / name
        if not path.is_file() or path.is_symlink() or not path.read_text(encoding="utf-8").strip():
            raise ValueError("missing or invalid governance record")
    registry = read(root / drift.REGISTRY)
    roles = {r["id"]: r["title"] for r in registry["roles"]}
    data = read(root / LEDGER)
    errors = lifecycle.validate(data, set(roles))
    if errors:
        return errors, [], []
    findings, debts = drift.check(root)
    errors.extend(findings)
    history = (root / DOCS / "GOVERNANCE_CHANGELOG.md").read_text(encoding="utf-8")
    for change in data["changes"]:
        if change["id"] not in history or change["revision"] not in history:
            errors.append("unrecorded authority or revision")
        revision = change["revision"]
        git(root, "merge-base", "--is-ancestor", revision, "HEAD")
        if base:
            git(root, "merge-base", "--is-ancestor", revision, base)
        for row in change["agents"]:
            if row["status"] == "VERIFIED" and any(msg.startswith(row["id"] + ":") for msg in debts):
                # Accepted role evidence can still live on a pending role PR.
                debts.append(row["id"] + ": accepted role evidence needs integration on this checkout")
    paths = []
    trusted = base or git(root, "rev-parse", "HEAD")
    if not lifecycle.SHA.fullmatch(trusted):
        return ["comparison base must be a full Git commit"], [], []
    errors.extend(receipt_errors(root, data, trusted))
    errors.extend(transfer_history_errors(root, data, trusted))
    if not base and any(c["status"] == "COMPLETE" for c in data["changes"]):
        errors.extend(history_errors(root, data, git(root, "rev-parse", "HEAD")))
    if base:
        errors.extend(history_errors(root, data, base))
        paths = drift.classify_paths(git(root, "diff", "--no-renames", "--name-only", base, "HEAD").splitlines())
    report = render(data, roles)
    dest = root / REPORT
    if dest.is_symlink():
        raise ValueError("register cannot be a symlink")
    if write and not errors:
        dest.write_bytes(report.encode("utf-8"))
    errors.extend(continuity(root))
    if not dest.is_file() or dest.read_text(encoding="utf-8") != report:
        errors.append("register differs from ledger, regenerate with --render")
    debts.extend(c["id"] + ": final disposition open" for c in data["changes"] if c["status"] == "OPEN")
    return sorted(set(errors)), sorted(set(debts + lifecycle.pending(data))), paths


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".", type=Path)
    parser.add_argument("--base", help="trusted base commit for drift and history checks")
    parser.add_argument("--render", action="store_true", help="refresh local Markdown from validated JSON")
    parser.add_argument("--strict", action="store_true", help="fail when adoption or reconciliation is pending")
    args = parser.parse_args()
    try:
        errors, debts, paths = evaluate(args.root.resolve(), base=args.base, write=args.render)
    except (OSError, TypeError, ValueError, KeyError, IndexError, subprocess.CalledProcessError) as exc:
        print("BLOCKED: governance input or Git history unavailable or invalid", type(exc).__name__)
        return 1
    # Never render user-controlled workflow commands or file contents into the Actions log.
    for prefix, entries in (("ERROR", errors), ("PENDING", debts), ("REVIEW PATH", paths)):
        for item in entries:
            print(prefix, ascii(item)[:180])
    print(f"Dry run: {len(errors)} errors, {len(debts)} pending, {len(paths)} paths for human impact review.")
    print("No approval, message, dispatch or research authorization issued.")
    return int(bool(errors or (args.strict and (debts or paths))))


if __name__ == "__main__":
    raise SystemExit(main())
