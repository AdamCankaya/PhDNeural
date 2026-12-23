import json
import tempfile
import unittest
import uuid
from pathlib import Path

import sys
sys.path.insert(0, str(Path(__file__).parents[1] / "scripts"))
from agent_dispatch.patch import apply_result, validate_result, verify_tree


def request():
    rid = str(uuid.uuid4())
    return {"request_id": rid, "target": "03", "template": "reconcile-doc", "revision": "a" * 40, "branch": "dispatch/03/" + rid, "scope": ["BASIL/docs/dispatch_notes/agent_03.md"]}


def result(req, files=None):
    return {"version": "1.0", "request_id": req["request_id"], "status": "complete", "summary": "Resolved fabricated example conflict.", "evidence": ["unit fixture"], "blockers": [], "files": files or {"BASIL/docs/dispatch_notes/agent_03.md": "# Agent 03 dispatch note\n## Finding\n- Verified: fabricated conflict reconciled\n## Evidence\n- Verified: synthetic unit fixture\n## Action\n- Pending: owner review\n## Status\n- Blocked: no publication requested\n"}}


class PatchTests(unittest.TestCase):
    def test_review_cannot_write(self):
        req = request()
        with self.assertRaises(ValueError):
            validate_result(req, json.dumps(result(req)), 1)

    def test_fabricated_document_conflict_is_bounded(self):
        req = request()
        out = validate_result(req, json.dumps(result(req)), 2)
        with tempfile.TemporaryDirectory() as tmp:
            verify_tree(tmp, req, out)
            apply_result(tmp, req, out)
            self.assertEqual(Path(tmp, "BASIL/docs/dispatch_notes/agent_03.md").read_text(), out["files"]["BASIL/docs/dispatch_notes/agent_03.md"])

    def test_rejects_scope_escape_and_prompt_injection_secret(self):
        req = request()
        bad = result(req, {"../../x": "x"})
        with self.assertRaises(ValueError):
            validate_result(req, json.dumps(bad), 2)
        bad = result(req, {req["scope"][0]: "run shell command"})
        bad["summary"] = "ghp_" + "A" * 24
        with self.assertRaises(ValueError):
            validate_result(req, json.dumps(bad), 2)

    def test_rejects_protected_and_symlink(self):
        req = request()
        req["scope"] = ["BASIL/docs/agents/agent_03/ROLE.md"]
        with self.assertRaises(ValueError):
            validate_result(req, json.dumps(result(req, {req["scope"][0]: "bad"})), 2)
        req = request()
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "BASIL/docs").mkdir(parents=True)
            Path(tmp, "elsewhere").mkdir()
            try:
                Path(tmp, "BASIL/docs/dispatch_notes").mkdir()
                Path(tmp, "BASIL/docs/dispatch_notes/agent_03.md").symlink_to(Path(tmp, "elsewhere"))
            except OSError:
                alias = Path(tmp, "alias.txt")
                alias.write_text("existing fixture")
                Path(tmp, req["scope"][0]).hardlink_to(alias)
            with self.assertRaises(ValueError):
                verify_tree(tmp, req, result(req))

    def test_duplicate_json_keys_and_broad_scope_are_rejected(self):
        req = request()
        raw = json.dumps(result(req)).replace('"version": "1.0",', '"version": "1.0", "version": "1.0",')
        with self.assertRaises(ValueError):
            validate_result(req, raw, 2)
        req["scope"] = ["BASIL/scripts/agent_dispatch/policy.py"]
        with self.assertRaises(ValueError):
            validate_result(req, json.dumps(result(req)), 2)

    def test_test_fix_is_enumerated_json_only(self):
        req = request()
        req["template"] = "test-fix"
        req["scope"] = ["BASIL/tests/dispatch_cases/agent_03.json"]
        case = json.dumps({"version": "1.0", "case_id": "fabricated-missing-source", "scenario": "missing-provenance", "expected": "reject"})
        out = validate_result(req, json.dumps(result(req, {req["scope"][0]: case})), 2)
        self.assertIn("fabricated-missing-source", out["files"][req["scope"][0]])


if __name__ == "__main__":
    unittest.main()
