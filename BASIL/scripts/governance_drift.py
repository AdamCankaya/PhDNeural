"""Offline, registry-driven checks for permanent BASIL governance records.

The checks report structural contradictions as errors and incomplete, honestly
recorded evidence as debts. They never grant approval or execution authority.
"""

from __future__ import annotations

import json
import re
from pathlib import Path


REGISTRY = Path("BASIL/docs/agents/agent_registry.json")
FIXTURE = Path("BASIL/tests/fixtures/approved_roles.json")
def _json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return None, f"{path.as_posix()}: unreadable JSON ({exc.__class__.__name__})"


def check(root: Path) -> tuple[list[str], list[str]]:
    """Return (hard_errors, open_debts) without consulting mutable conversation state."""
    root = Path(root)
    errors: list[str] = []
    debts: list[str] = []
    registry_path = root / REGISTRY
    fixture_path = root / FIXTURE
    reg = _json(registry_path)
    approved = _json(fixture_path)
    if isinstance(reg, tuple):
        return [reg[1]], ["Registry review could not be completed"]
    if isinstance(approved, tuple):
        return [approved[1]], ["Independent identity comparison could not be completed"]
    roles = reg.get("roles") if isinstance(reg, dict) else None
    if not isinstance(roles, list):
        return [f"{REGISTRY.as_posix()}: roles must be an array"], ["Registry review incomplete"]
    by_id: dict[str, dict] = {}
    owners: list[tuple[str, str]] = []
    for role in roles:
        if not isinstance(role, dict):
            errors.append("registry contains a non-object role")
            continue
        agent = role.get("id")
        if not isinstance(agent, str) or not re.fullmatch(r"0[1-7]", agent):
            errors.append(f"invalid permanent agent id: {agent!r}")
            continue
        if agent in by_id:
            errors.append(f"duplicate agent id {agent}")
            continue
        by_id[agent] = role
        expected = approved.get(agent) if isinstance(approved, dict) else None
        if not isinstance(expected, list) or not expected or role.get("title") != expected[0]:
            errors.append(f"{agent}: registry title differs from the approved identity fixture")
        if role.get("automation_eligible") is not False:
            errors.append(f"{agent}: dispatch eligibility must remain false")
        restrictions = role.get("research_restrictions")
        if not isinstance(restrictions, str) or not all(
            word in restrictions.casefold() for word in ("authorization", "p0")
        ):
            errors.append(f"{agent}: research restriction is missing authorization or P0 control")
        if role.get("identifier") != (expected[1] if isinstance(expected, list) and len(expected)>1 else None):
            errors.append(f"{agent}: communication identifier conflicts with permanent routing")
        for field in ("charter", "handoff", "decisions"):
            relative = role.get(field)
            if (relative != f"BASIL/docs/agents/agent_{agent}/" + {"charter": "ROLE.md", "handoff": "HANDOFF.md", "decisions": "DECISIONS.md"}[field]
                    or not (root / relative).is_file() or (root / relative).is_symlink()):
                errors.append(f"{agent}: missing registered {field} file")
        scopes = role.get("exclusive_paths")
        expected_scope = f"BASIL/docs/agents/agent_{agent}"
        if not isinstance(scopes, list) or not scopes:
            errors.append(f"{agent}: exclusive ownership paths must be a non-empty array")
            scopes = []
        normalized_scopes = []
        for path in scopes:
            if (not isinstance(path, str) or not path.strip() or path != path.strip()
                    or "\\" in path or path.startswith("/")
                    or not path.startswith("BASIL/")
                    or any(part in ("", ".", "..") for part in path.split("/"))
                    or Path(path).is_absolute()):
                errors.append(f"{agent}: invalid exclusive ownership path {path!r}")
            else:
                canonical = path.casefold().rstrip("/")
                allowed_extra = {
                    "04": {"basil/docs/agents/readme.md", "basil/docs/agents/agent_registry.md",
                           "basil/docs/agents/agent_registry.json", "basil/docs/agents/agent_coordination_protocol.md",
                           "basil/docs/agents/agent_handoff_protocol.md", "basil/docs/agents/recovery_runbook.md",
                           "basil/docs/agents/templates", "basil/docs/agents/organizational_structure.md",
                           "basil/docs/agents/responsibility_matrix.md", "basil/docs/agents/communication_matrix.md",
                           "basil/docs/agents/workstreams.md", "basil/docs/agents/investigator_guide.md",
                           "basil/docs/agents/dispatch_and_recovery.md", "basil/docs/agents/dispatch_adoption.md",
                           "basil/docs/agents/pr_merge_and_release_policy.md",
                           "basil/docs/agents/pr_merge_register.md"},
                    "05": {"basil/docs/scientific_review"},
                    "06": {"basil/docs/scholarship"},
                }.get(agent, set())
                if (canonical != expected_scope.casefold()
                        and not canonical.startswith(expected_scope.casefold() + "/")
                        and canonical not in allowed_extra):
                    errors.append(f"{agent}: exclusive ownership scope is not registered for this role")
                normalized_scopes.append(canonical)
                owners.append((agent, canonical))
        if len(normalized_scopes) != len(set(normalized_scopes)):
            errors.append(f"{agent}: duplicate exclusive ownership path")
        if agent == "07" and str(role.get("registration", "")).casefold().startswith("pending"):
            debts.append("07: registration metadata predates investigator confirmation; reconcile registry and charter with owner")
        for field, file_field in (("charter", "ROLE.md"), ("handoff", "HANDOFF.md"), ("decisions", "DECISIONS.md")):
            path = role.get(field)
            if (path == f"BASIL/docs/agents/agent_{agent}/{file_field}" and (root / path).is_file()
                    and not (root / path).is_symlink()):
                content = (root / path).read_text(encoding="utf-8")
                if re.search(r"(?im)^\s*(?:research authorization|research training|patient access)\s*[:=]\s*(?:authorized|approved|granted|enabled)\b", content):
                    errors.append(f"{agent}: role records cannot grant research authorization")
                if file_field != "DECISIONS.md" and role.get("title", "") not in content:
                    debts.append(f"{agent}: {file_field} does not yet state the current registry title")
    if set(by_id) != set(approved):
        errors.append("registry permanent roles must contain exactly IDs 01 through 07")
    for index, (agent, path) in enumerate(owners):
        for other, candidate in owners[index + 1:]:
            if path == candidate or path.startswith(candidate + "/") or candidate.startswith(path + "/"):
                errors.append(f"exclusive ownership overlap: {agent}:{path} and {other}:{candidate}")
    coord = root / "BASIL/docs/agents/AGENT_COORDINATION_PROTOCOL.md"
    if coord.is_file():
        text = coord.read_text(encoding="utf-8")
        for identifier in (fields[1] for fields in approved.values()):
            if not re.search(r"(?<![A-Z_])" + re.escape(identifier) + r"(?![A-Z_])", text):
                errors.append(f"coordination protocol lacks registered route {identifier}")
        if "#520" not in text or "#492" not in text:
            errors.append("coordination protocol must preserve BRCA issues #492 and #520")
        if any(term not in text for term in ("P0", "7904482795", "18-item", "Keep the independent test sealed", "No research reservation, training or release")):
            errors.append("coordination protocol omits P0 research integrity")
    else:
        errors.append("coordination protocol is missing")
    matrix = root / REGISTRY.parent / "RESPONSIBILITY_MATRIX.md"
    if matrix.is_file():
        rows = [line.split("|")[1:-1] for line in matrix.read_text(encoding="utf-8").splitlines()
                if line.startswith("| ")]
        for row in rows:
            if len(row) == 9 and re.search(r"(?i)\b(?:agent\s*)?0[1-7]\b", row[5]):
                errors.append(f"agent occupying a human decision seat: {row[0].strip()}")
    else:
        errors.append("missing responsibility matrix")
    return sorted(set(errors)), sorted(set(debts))


def classify_paths(paths: list[str]) -> list[str]:
    """Return sorted governance paths that warrant an impact review.

    Progress-only role handoffs, decision logs, acknowledgements, adoption
    registers, and changelogs are excluded to avoid recursive adoption cycles.
    """
    result = set()
    for raw in paths:
        path = raw.replace("\\", "/").lstrip("/")
        lower = path.casefold()
        if lower.endswith(("/handoff.md", "/decisions.md", "/governance_adoption.json",
                           "/governance_adoption_register.md", "/governance_changelog.md",
                           "/dispatch_adoption.md", "/goal_state.md")):
            continue
        if (path == "AGENTS.md" or lower.startswith((".cursor/rules/", "basil/.cursor/rules/",
                ".github/workflows/", "basil/docs/agents/", "basil/docs/plans/",
                "basil/scripts/agent_dispatch/", "basil/verification/proposed-main-ruleset",
                "basil/scripts/validate_governance", "basil/scripts/validate_agent_continuity",
                "basil/scripts/governance_", "basil/tests/fixtures/approved_roles",
                "basil/phd_basil_master_plan.md"))):
            result.add(path)
    return sorted(result)
