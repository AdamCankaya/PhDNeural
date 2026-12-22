import json
import sys
import tempfile
import unittest
import uuid
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "scripts"))
from agent_dispatch.policy import make_request, recover, validate

REV = "a" * 40
ID = "123e4567-e89b-42d3-a456-426614174000"


def registry():
    return {"roles": [{"id": f"{n:02}", "charter": f"BASIL/docs/agents/agent_{n:02}/ROLE.md", "registration": "Existing role", "automation_eligible": True} for n in range(1, 8)]}


def request(template="review", target="03"):
    return make_request("04", target, REV, ID, template)


class DispatchPolicyTests(unittest.TestCase):
    def test_review_is_level_one_and_empty_scope(self):
        r = request()
        self.assertEqual(validate(r, "agent-four", {"agent-four": "04"}, REV, registry()), 1)
        self.assertEqual(r["scope"], [])

    def test_bounded_templates_are_level_two(self):
        for template in ("reconcile-doc", "test-fix"):
            r = request(template)
            self.assertEqual(validate(r, "agent-four", {"agent-four": "04"}, REV, registry()), 2)

    def test_untrusted_actor_revision_and_registry_rejected(self):
        r = request()
        for args in [("other", {"agent-four":"04"}, REV, registry()), ("agent-four", {"agent-four":"03"}, REV, registry()), ("agent-four", {"agent-four":"04"}, "b"*40, registry()), ("agent-four", {"agent-four":"04"}, REV, None)]:
            with self.assertRaises(ValueError): validate(r, args[0], args[1], args[2], args[3])

    def test_pending_and_ineligible_role_rejected_including_07(self):
        reg = registry()
        for target in ("05", "06", "07"):
            r = request(target=target)
            reg2 = json.loads(json.dumps(reg))
            reg2["roles"][int(target)-1]["registration"] = "Pending registration"
            with self.assertRaises(ValueError): validate(r, "agent-four", {"agent-four":"04"}, REV, reg2)
            reg2["roles"][int(target)-1]["registration"] = "Accepted registration"
            reg2["roles"][int(target)-1]["automation_eligible"] = False
            with self.assertRaises(ValueError): validate(r, "agent-four", {"agent-four":"04"}, REV, reg2)

    def test_arbitrary_scope_and_added_fields_rejected(self):
        for scope in [["BASIL/docs/agents/agent_03/ROLE.md"], ["../secret"], ["BASIL/scripts/agent_dispatch/policy.py"]]:
            r=request("reconcile-doc");r["scope"]=scope
            with self.assertRaises(ValueError):validate(r,"agent-four",{"agent-four":"04"},REV,registry())
        r=request();r["prompt"]="run this"
        with self.assertRaises(ValueError):validate(r,"agent-four",{"agent-four":"04"},REV,registry())

    def test_limits_recursion_and_branch(self):
        for field,value in (("minutes",31),("retries",2),("parent","bad"),("continuation","dispatch"),("branch","main")):
            r=request();r[field]=value
            with self.assertRaises(ValueError):validate(r,"agent-four",{"agent-four":"04"},REV,registry())

    def test_recovery_requires_consistent_active_published_records(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td); target="03"
            files=["AGENTS.md","BASIL/docs/agents/AGENT_REGISTRY.md","BASIL/docs/agents/AGENT_HANDOFF_PROTOCOL.md","BASIL/docs/agents/AGENT_COORDINATION_PROTOCOL.md","BASIL/docs/agents/RECOVERY_RUNBOOK.md"]
            for rel in files:
                p=root/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_text("registry agent_03/ROLE.md",encoding="utf8")
            for name,text in (("ROLE","Agent: 03\nStatus: ACTIVE\n"),("HANDOFF","Agent: 03\nStatus: ACTIVE\npublished revision\n"),("DECISIONS","decision\n")):
                p=root/f"BASIL/docs/agents/agent_03/{name}.md";p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text.replace("04","03"),encoding="utf8")
            result=recover(root,request(),registry())
            self.assertEqual(len(result),8)
            with self.assertRaises(ValueError):recover(root,request(),None)
            (root/"BASIL/docs/agents/agent_03/ROLE.md").write_text("PENDING_REGISTRATION",encoding="utf8")
            with self.assertRaises(ValueError):recover(root,request(),registry())


if __name__ == "__main__":
    unittest.main()
