"""Fail-closed policy and continuity recovery for agent dispatch requests."""
from __future__ import annotations

import json
import re
import uuid
from pathlib import Path

AGENTS = {f"{i:02d}" for i in range(1, 8)}
SECURITY = (".github/", "BASIL/scripts/agent_dispatch/", "BASIL/docs/agents/", "BASIL/verification/")
TASKS = {"review", "reconcile-doc", "test-fix"}
_UUID = re.compile(r"^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$")
_SHA = re.compile(r"^[0-9a-f]{40}$")


def _uuid(value: object, field: str, nullable: bool = False) -> None:
    if nullable and value is None:
        return
    if not isinstance(value, str) or not _UUID.fullmatch(value):
        raise ValueError(f"invalid {field}")


def _safe_path(path: object) -> bool:
    if not isinstance(path, str) or not path or "\\" in path or path.startswith("/"):
        return False
    parts = path.split("/")
    return all(p not in ("", ".", "..") for p in parts) and not any(path.startswith(x) for x in SECURITY)


def validate(request: dict, actor: str, principals: dict, revision: str, registry: dict | None = None) -> int:
    """Return authorization level 1/2, rejecting any untrusted or unbounded request."""
    required = {"version", "request_id", "requester", "target", "task_type", "template", "milestone", "priority", "revision", "branch", "scope", "dependencies", "reference", "acceptance", "contracts", "minutes", "retries", "parent", "continuation"}
    if not isinstance(request, dict) or set(request) != required:
        raise ValueError("request fields must exactly match schema 1.0")
    _uuid(request["request_id"], "request_id")
    _uuid(request["parent"], "parent", True)
    if request["version"] != "1.0" or request["requester"] not in AGENTS or request["target"] not in AGENTS:
        raise ValueError("unsupported version or agent")
    if registry is None:
        raise ValueError("reviewed machine registry is required")
    entries = registry.get("roles", [])
    ids = [r.get("id") for r in entries if isinstance(r, dict)]
    roles = {r.get("id"): r for r in entries if isinstance(r, dict)}
    if len(ids) != len(set(ids)):
        raise ValueError("duplicate role bindings in registry")
    for role_id in (request["requester"], request["target"]):
        role = roles.get(role_id)
        if not role or role.get("registration") not in ("Existing role", "Accepted registration") or role.get("automation_eligible") is not True:
            raise ValueError(f"role {role_id} is not registered and automation eligible")
    if principals.get(actor) != request["requester"] or actor not in principals:
        raise ValueError("actor is not an authenticated principal for requester")
    if not _SHA.fullmatch(str(request["revision"])) or request["revision"] != revision:
        raise ValueError("revision must equal trusted dispatch revision")
    if request["task_type"] not in TASKS or request["template"] != request["task_type"]:
        raise ValueError("unapproved task template")
    if request["requester"] == request["target"]:
        raise ValueError("self-dispatch is not permitted")
    if request["branch"] != f"dispatch/{request['target']}/{request['request_id']}":
        raise ValueError("branch must be the isolated request branch")
    scope = request["scope"]
    allowed = {"review": [], "reconcile-doc": [f"BASIL/docs/dispatch_notes/agent_{request['target']}.md"], "test-fix": [f"BASIL/tests/dispatch_cases/agent_{request['target']}.json"]}
    if not isinstance(scope, list) or scope != allowed[request["template"]] or any(not _safe_path(p) for p in scope):
        raise ValueError("scope must exactly match the approved template")
    for field in ("dependencies", "acceptance"):
        if not isinstance(request[field], list) or any(not isinstance(x, str) or not x.strip() or len(x) > 240 for x in request[field]):
            raise ValueError(f"invalid {field}")
    if (len(request["dependencies"]) > 8 or len(set(request["dependencies"])) != len(request["dependencies"])
            or request["request_id"] in request["dependencies"] or any(not _UUID.fullmatch(x) for x in request["dependencies"])):
        raise ValueError("dependencies must be completed request IDs")
    if request["acceptance"] != ["Run scoped verification and report evidence or blocker"] or request["contracts"] != {"dispatch": "1.0", "P0": "1.0.0"}:
        raise ValueError("acceptance and contract payload must use fixed approved values")
    if type(request["reference"]) is not int or request["reference"] < 1:
        raise ValueError("invalid issue or pull request reference")
    if request["milestone"] != "bounded engineering" or request["priority"] not in ("low", "normal"):
        raise ValueError("unapproved purpose or priority")
    if not isinstance(request["contracts"], dict) or any(not isinstance(k, str) or not isinstance(v, str) for k, v in request["contracts"].items()):
        raise ValueError("contracts must map names to versions")
    if type(request["minutes"]) is not int or not 1 <= request["minutes"] <= 30 or type(request["retries"]) is not int or not 0 <= request["retries"] <= 1:
        raise ValueError("execution budget exceeds policy")
    if request["continuation"] not in ("none", "review"):
        raise ValueError("invalid continuation policy")
    return 1 if request["template"] == "review" else 2


def make_request(requester: str, target: str, revision: str, request_id: str, template: str = "review", reference: int = 520, parent: str | None = None, continuation: str = "none") -> dict:
    """Build a bounded request; caller must still authenticate and policy-validate it."""
    scopes = {"review": [], "reconcile-doc": [f"BASIL/docs/dispatch_notes/agent_{target}.md"], "test-fix": [f"BASIL/tests/dispatch_cases/agent_{target}.json"]}
    if template not in scopes:
        raise ValueError("unknown template")
    return {"version": "1.0", "request_id": request_id, "requester": requester, "target": target, "task_type": template, "template": template, "milestone": "bounded engineering", "priority": "normal", "revision": revision, "branch": f"dispatch/{target}/{request_id}", "scope": scopes[template], "dependencies": [], "reference": reference, "acceptance": ["Run scoped verification and report evidence or blocker"], "contracts": {"dispatch": "1.0", "P0": "1.0.0"}, "minutes": 10, "retries": 0, "parent": parent, "continuation": continuation}


def recover(root: str | Path, request: dict, registry: dict | None = None) -> dict[str, str]:
    """Read published continuity only when registry identity and role files agree."""
    root = Path(root).resolve()
    target = request.get("target")
    if target not in AGENTS or registry is None:
        raise ValueError("unknown recovery role")
    registered = next((r for r in registry.get("roles", []) if r.get("id") == target), None)
    if not registered or registered.get("registration") not in ("Existing role", "Accepted registration") or registered.get("automation_eligible") is not True:
        raise ValueError("role is not registered and automation eligible")
    rels = ["AGENTS.md", "BASIL/docs/agents/AGENT_REGISTRY.md", "BASIL/docs/agents/AGENT_HANDOFF_PROTOCOL.md", "BASIL/docs/agents/AGENT_COORDINATION_PROTOCOL.md", "BASIL/docs/agents/RECOVERY_RUNBOOK.md"]
    rels += [f"BASIL/docs/agents/agent_{target}/{name}.md" for name in ("ROLE", "HANDOFF", "DECISIONS")]
    result = {}
    for rel in rels:
        path = root / rel
        if path.resolve() != path:
            raise ValueError("linked continuity record")
        if root not in path.parents or not path.is_file() or path.is_symlink():
            raise ValueError(f"missing published continuity record: {rel}")
        data = path.read_text(encoding="utf-8")
        if not data.strip() or "<<<<<<<" in data or "=======" in data or ">>>>>>>" in data:
            raise ValueError(f"unresolved continuity conflict: {rel}")
        result[rel] = data
    registry = result["BASIL/docs/agents/AGENT_REGISTRY.md"]
    role = result[f"BASIL/docs/agents/agent_{target}/ROLE.md"]
    charter = registered.get("charter")
    handoff = result[f"BASIL/docs/agents/agent_{target}/HANDOFF.md"]
    decisions = result[f"BASIL/docs/agents/agent_{target}/DECISIONS.md"]
    for record in (role, handoff):
        ids = re.findall(r"(?im)^(?:- )?Agent: (\d+)\s*$", record)
        states = re.findall(r"(?im)^(?:- )?(?:Operational )?status: (\w+)", record)
        if ids != [target] or states != ["ACTIVE"]:
            raise ValueError("identity or operational status not uniquely established")
    if charter != f"BASIL/docs/agents/agent_{target}/ROLE.md" or f"agent_{target}/ROLE.md" not in registry or f"Agent: {target}" not in role or "ACTIVE" not in role or f"Agent: {target}" not in handoff or "Status: ACTIVE" not in handoff or not decisions.strip():
        raise ValueError("role is not verifiably registered and active")
    return result
