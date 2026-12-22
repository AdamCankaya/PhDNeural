"""No network, credentials, original role records, or real PRs."""
import json
import os
from pathlib import Path
import subprocess
import tempfile
import uuid

from .core import CONFLICT, check_output, context, resume
from .ledger import Ledger, MemoryStore, require
from .patch import apply_result
from .policy import make_request


def fabricated(root):
    registry = {"roles": []}
    shared = root / "BASIL/docs/agents"
    shared.mkdir(parents=True)
    (root / "AGENTS.md").write_text("Offline mock only. No research.", encoding="utf8")
    for file in ("AGENT_HANDOFF_PROTOCOL", "AGENT_COORDINATION_PROTOCOL", "RECOVERY_RUNBOOK"):
        (shared / (file + ".md")).write_text("Only synthetic engineering.", encoding="utf8")
    for role in ("03", "04"):
        folder = shared / ("agent_" + role)
        folder.mkdir()
        registry["roles"].append(dict(id=role, registration="Existing role",
                                      automation_eligible=True,
                                      charter=f"BASIL/docs/agents/agent_{role}/ROLE.md"))
        for file in ("ROLE", "HANDOFF", "DECISIONS"):
            (folder / (file + ".md")).write_text(
                f"Agent: {role}\nStatus: ACTIVE\nFabricated record. Research blocked.\n", encoding="utf8")
    (shared / "AGENT_REGISTRY.md").write_text("agent_03/ROLE.md agent_04/ROLE.md", encoding="utf8")
    path = root / "BASIL/docs/dispatch_notes/agent_03.md"
    path.parent.mkdir()
    path.write_text(CONFLICT, encoding="utf8")
    return registry


def demo():
    with tempfile.TemporaryDirectory(prefix="basil-dispatch-fixture-") as tmp:
        root = Path(tmp)
        def git(*args):
            env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
            env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)
            return subprocess.check_output(["git", "-c", "user.name=Fixture", "-c",
                                            "user.email=fixture@example.invalid", "-c",
                                            "core.hooksPath=" + str(root / "absent"), *args],
                                           cwd=root, env=env, text=True).strip()

        git("init", "-q", "-b", "main")
        registry = fabricated(root)
        git("add", "AGENTS.md", "BASIL")
        git("commit", "-qm", "Independently fabricated documentation conflict")
        base = git("rev-parse", "HEAD")
        store = MemoryStore()
        store.state["disabled"] = False  # Temporary in-memory mock only.
        ledger = Ledger(store)
        q = make_request("04", "03", base, str(uuid.uuid4()), "reconcile-doc", continuation="review")
        for role in ("03", "04"):
            ledger.local(role, "fixture-" + role, "offline" + role, "claim")
            ledger.local(role, "fixture-" + role, "offline" + role, "release")
        level, _ = context(root, q, "fixture-04", {"fixture-04": "04"}, base, registry, {})
        rid = q["request_id"]
        ledger.start(q, "mock-1")
        git("switch", "-qc", q["branch"])
        response = json.dumps(dict(request_id=rid, decision="reconciled"))
        result = check_output(root, q, response, level)
        apply_result(root, q, result)
        git("add", "--", *q["scope"])
        git("diff", "--cached", "--check")
        git("commit", "-qm", "Resolve synthetic note only")
        commit = git("rev-parse", "HEAD")
        require(git("diff", "--name-only", base, commit).splitlines() == q["scope"])
        require(git("show", "main:" + q["scope"][0]).strip() == CONFLICT.strip())
        require("<<<<<<<" not in git("show", "HEAD:" + q["scope"][0]))
        report = dict(commit=commit, files=q["scope"], verified=True, pr=1, mock=True)
        ledger.finish(rid, "mock-1", "complete", report, str(uuid.uuid4()))
        ledger.once(rid, "mock-1", "notice")
        parent = store.state["requests"][rid]
        follow = resume(parent)
        git("switch", "-q", "main")
        review, _ = context(root, follow, "fixture-03", {"fixture-03": "03"}, base,
                            registry, {"verified_parent": report})
        ledger.start(follow, "mock-2")
        child = follow["request_id"]
        require(not check_output(root, follow, json.dumps(dict(request_id=child, decision="reviewed")),
                                 review)["files"])
        ledger.finish(child, "mock-2", "complete", dict(verified=True, files=[]))
        require(all(o["kind"] == "released" for o in store.state["owners"].values()))
        return dict(mock=True, route="04 -> 03 -> 04", requests=2, branch=q["branch"],
                    modified=q["scope"], base=base, commit=commit, verification="passed",
                    ownership="released", remote_writes=0, model_calls=0)


if __name__ == "__main__":
    print(json.dumps(demo(), sort_keys=True))
