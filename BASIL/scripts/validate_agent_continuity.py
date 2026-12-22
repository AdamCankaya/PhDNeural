"""Offline structural checks for BASIL's agent continuity records."""

from __future__ import annotations

import argparse
from datetime import datetime
import posixpath
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROLE_HEADINGS = ("Identity", "Mission", "Phase", "Scope and exclusions", "Ownership", "Policies", "Verification", "Dependencies", "Investigator approval", "Deliverables", "References")
HANDOFF_HEADINGS = ("Identity", "Assignment", "Revision", "Progress", "Verification", "Dependencies", "Blockers", "Restrictions", "Next action", "Recovery")
SHARED = {
    "README.md": ("Start here", "Verification"),
    "AGENT_REGISTRY.md": ("Roles", "Exclusive ownership"),
    "AGENT_HANDOFF_PROTOCOL.md": ("Startup", "Checkpoints", "Publication"),
    "AGENT_COORDINATION_PROTOCOL.md": ("Ownership", "Coordination", "Research integrity"),
    "RECOVERY_RUNBOOK.md": ("Recovery", "Scenarios"),
    "templates/ROLE_TEMPLATE.md": ROLE_HEADINGS,
    "templates/HANDOFF_TEMPLATE.md": HANDOFF_HEADINGS,
    "templates/DECISION_LOG_TEMPLATE.md": ("Identity", "Decisions"),
    "templates/REPLACEMENT_PROMPT.md": ("Prompt",),
}
AGENT_FILES = ("ROLE.md", "HANDOFF.md", "DECISIONS.md")
HANDOFF_TIME = re.compile(r"(?m)^Updated: \d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
DECISION_FIELDS = ("Date", "Context", "Decision", "Alternatives", "Evidence", "Consequences", "Authority", "Approval", "Supersedes")


def validate(root: Path) -> list[str]:
    base = root / "BASIL" / "docs" / "agents"
    errors: list[str] = []
    files = [base / name for name in SHARED]
    for number in range(1, 7):
        folder = base / f"agent_{number:02}"
        files.extend(folder / name for name in AGENT_FILES)
    for path in files:
        if not path.is_file():
            errors.append(f"missing required file: {path.relative_to(root)}")
    for name, headings in SHARED.items():
        path = base / name
        if path.is_file():
            _check(path, headings, root, errors)
    for number in range(1, 7):
        folder = base / f"agent_{number:02}"
        for name, headings in (("ROLE.md", ROLE_HEADINGS), ("HANDOFF.md", HANDOFF_HEADINGS), ("DECISIONS.md", ("Identity", "Decisions"))):
            path = folder / name
            if not path.is_file():
                continue
            _check(path, headings, root, errors)
            content = path.read_text(encoding="utf-8")
            if re.findall(r"(?m)^(?:- )?Agent: (.*)$", content) != [f"{number:02}"]:
                errors.append(f"{path.relative_to(root)}: invalid or missing agent identifier")
            if name == "HANDOFF.md":
                sections = re.split(r"(?m)^## (.+)$", content)
                bodies = dict(zip(sections[1::2], sections[2::2]))
                for section, label in (("Identity", "Role"), ("Assignment", "Milestone"),
                                       ("Revision", "Branch"), ("Next action", "Action")):
                    values = re.findall(rf"(?m)^{label}:[ \t]*(.*)$", bodies.get(section, ""))
                    if len(values) != 1 or values[0].strip().lower() in {"", "unknown", "tbd", "-", "none", "n/a"}:
                        errors.append(f"{path.relative_to(root)}: missing usable {label} in {section}")
                if len(content.splitlines()) > 59:
                    errors.append(f"{path.relative_to(root)}: handoff exceeds 59 lines")
                try:
                    stamps = HANDOFF_TIME.findall(content)
                    if len(stamps) != 1:
                        raise ValueError
                    datetime.strptime(stamps[0], "Updated: %Y-%m-%dT%H:%M:%SZ")
                except ValueError:
                    errors.append(f"{path.relative_to(root)}: missing UTC Updated timestamp")
                if not re.search(r"(?im)^## Recovery\s*\n(?!##)(?:\s*\n)*\S", content):
                    errors.append(f"{path.relative_to(root)}: recovery instructions are empty")
            if name == "DECISIONS.md":
                seen = set()
                for entry in re.finditer(r"(?m)^### (.+)$", content):
                    key = entry.group(1).strip()
                    if not re.fullmatch(rf"A{number:02}-DEC-\d{{4}}", key) or key in seen:
                        errors.append(f"{path.relative_to(root)}: invalid or duplicate decision {key}")
                    end = re.search(r"(?m)^### ", content[entry.end():])
                    block = content[entry.end():entry.end() + end.start()] if end else content[entry.end():]
                    for field in DECISION_FIELDS:
                        if not re.search(rf"(?m)^{field}:[ \t]*\S", block):
                            errors.append(f"{path.relative_to(root)}: {entry.group(1)} missing {field}")
                    supersedes = re.search(r"(?m)^Supersedes:[ \t]*(.+)$", block)
                    if supersedes and supersedes.group(1).strip() not in seen | {"NONE"}:
                        errors.append(f"{path.relative_to(root)}: supersession must name a decision identifier")
                    seen.add(key)
    _check_ownership(base, root, errors)
    coord = base / "AGENT_COORDINATION_PROTOCOL.md"
    if coord.is_file():
        content = coord.read_text(encoding="utf-8").lower()
        for reference in ("p0", "#520", "#492", "research_integrity.md"):
            if reference not in content:
                errors.append(f"{coord.relative_to(root)}: missing required reference {reference}")
    return errors


def _check(path: Path, headings: tuple[str, ...], root: Path, errors: list[str]) -> None:
    text = path.read_text(encoding="utf-8")
    for heading in headings:
        match = re.search(rf"(?m)^## {re.escape(heading)}\s*$", text)
        if not match:
            errors.append(f"{path.relative_to(root)}: missing section ## {heading}")
        else:
            tail = text[match.end():]
            following = re.search(r"(?m)^## ", tail)
            body = tail[:following.start()] if following else tail
            if not body.strip():
                errors.append(f"{path.relative_to(root)}: empty section ## {heading}")
    for target in LINK.findall(text):
        if target.startswith(("https://", "http://", "mailto:")):
            continue
        relative, _, anchor = target.partition("#")
        dest = (path.parent / relative).resolve() if relative else path
        if not dest.is_relative_to(root) or not dest.exists():
            errors.append(f"{path.relative_to(root)}: broken link {target}")
        elif anchor and dest.is_file():
            slug = re.sub(r"[^a-z0-9 -]", "", anchor.lower()).replace(" ", "-")
            headings = {re.sub(r"[^a-z0-9 -]", "", m.group(1).lower()).replace(" ", "-") for m in re.finditer(r"(?m)^#{1,6} +(.+?)\s*#*\s*$", dest.read_text(encoding="utf-8"))}
            if slug not in headings:
                errors.append(f"{path.relative_to(root)}: broken anchor {target}")


def _check_ownership(base: Path, root: Path, errors: list[str]) -> None:
    registry = base / "AGENT_REGISTRY.md"
    if not registry.is_file():
        return
    in_table = False
    owners: dict[str, str] = {}
    for line in registry.read_text(encoding="utf-8").splitlines():
        if line.strip() == "## Exclusive ownership":
            in_table = True
            continue
        if in_table and line.startswith("## "):
            break
        if not in_table or not line.startswith("|") or line.startswith("| Agent") or line.startswith("| ---"):
            continue
        cols = [part.strip().strip("`") for part in line.strip("|").split("|")]
        if len(cols) != 2 or not re.fullmatch(r"0[1-6]", cols[0]) or not cols[1].startswith("BASIL/"):
            errors.append(f"{registry.relative_to(root)}: invalid exclusive ownership row: {line}")
            continue
        path = posixpath.normpath(cols[1]).lower()
        if not path.startswith("basil/") or "\\" in path:
            errors.append(f"{registry.relative_to(root)}: invalid ownership path {path}")
            continue
        for previous, owner in owners.items():
            if path == previous or path.startswith(previous + "/") or previous.startswith(path + "/"):
                errors.append(f"{registry.relative_to(root)}: overlapping exclusive ownership {owner} {previous} and {cols[0]} {path}")
        owners[path] = cols[0]
    for i in range(1, 7):
        if owners.get(f"basil/docs/agents/agent_{i:02}") != f"{i:02}":
            errors.append(f"{registry.relative_to(root)}: missing exclusive owner for agent_{i:02}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT, help="repository root")
    args = parser.parse_args()
    errors = validate(args.root.resolve())
    if errors:
        print("\n".join(errors))
        return 1
    print("Agent continuity documentation is valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
