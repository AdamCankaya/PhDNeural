"""Check the wire contract and server agree, without optional CI dependencies."""
import json
from pathlib import Path
import re
import sys
import unittest

sys.path.insert(0, str(Path(__file__).parents[1] / "scripts"))
from agent_dispatch import governance
from agent_dispatch.ledger import Denied

SCHEMA = json.loads(Path(governance.__file__).with_name("governance.schema.json").read_text())
SHA = "a" * 40
SESSION = "123e4567-e89b-42d3-a456-426614174000"
NOTICE = dict(version="1.0", kind="governance-delivery", role="03",
              governance_id="GOV-2026-005", revision=SHA, source_pr=572, notice=123)
REPLY = dict(NOTICE, kind="governance-receipt", session=SESSION, reply=456)


def conforms(variant, obj):
    """Exercise the exact subset of JSON Schema used here."""
    if set(obj) != set(variant["required"]):
        return False
    for key, rule in variant["properties"].items():
        value = obj[key]
        if "const" in rule and value != rule["const"]:
            return False
        if "enum" in rule and value not in rule["enum"]:
            return False
        if rule.get("type") == "integer":
            if type(value) is not int or not rule["minimum"] <= value <= rule["maximum"]:
                return False
        if rule.get("type") == "string" and not isinstance(value, str):
            return False
        if "pattern" in rule and not re.fullmatch(rule["pattern"], value):
            return False
    return True


class GovernanceSchemaTests(unittest.TestCase):
    def check(self, payload, valid):
        actor = "20" if payload["kind"] == governance.RECEIPT and payload["role"] != "04" else "10"
        matches = sum(conforms(v, payload) for v in SCHEMA["oneOf"])
        self.assertEqual(matches, int(valid))
        args = payload, actor, {"10": "04", "20": "03"}, SHA
        if valid:
            governance.check_payload(*args)
        else:
            with self.assertRaises((Denied, ValueError, TypeError)):
                governance.check_payload(*args)

    def test_strict_schema(self):
        self.assertEqual(len(SCHEMA["oneOf"]), 2)
        for variant in SCHEMA["oneOf"]:
            self.assertIs(variant["additionalProperties"], False)
            self.assertEqual(set(variant["required"]), set(variant["properties"]))

    def test_valid(self):
        for payload in (NOTICE, REPLY, dict(REPLY, role="04")):
            self.check(payload, True)

    def test_unknown_property(self):
        self.check(dict(NOTICE, prompt="untrusted"), False)

    def test_wrong_version(self):
        self.check(dict(NOTICE, version="2.0"), False)

    def test_wrong_kind(self):
        self.check(dict(NOTICE, kind="model-request"), False)

    def test_cannot_index_own_notice(self):
        self.check(dict(NOTICE, role="04"), False)

    def test_invalid_authority(self):
        self.check(dict(REPLY, governance_id="GOV-bad"), False)
        self.check(dict(REPLY, revision="abc"), False)

    def test_bad_identifiers(self):
        for value in (0, True, 2**63):
            self.check(dict(NOTICE, source_pr=value), False)

    def test_bad_receipt_uuid(self):
        for value in ("not-a-uuid", SESSION.upper(), SESSION.replace("-42d3", "-12d3")):
            self.check(dict(REPLY, session=value), False)
