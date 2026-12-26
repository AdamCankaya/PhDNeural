"""Synthetic tests for the revision-bound governance ownership gate."""

from __future__ import annotations

import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts import governance_transfer as gate
from scripts import validate_governance as cli


ACTIVITIES = ("Permanent governance adoption", "Documentation governance")


def rows(owner: str = "04") -> list[list[str]]:
    return [
        [activity, owner, owner, "01–07 by scope", "Independent reviewer", "Adam",
         "A", "Revision-bound evidence", "No self-acceptance"]
        for activity in ACTIVITIES
    ]


def receipt(**changes: object) -> dict[str, object]:
    value: dict[str, object] = {
        "change_id": "GOV-2026-007",
        "revision": "a" * 40,
        "previous_owner": "04",
        "owner": "07",
        "effective_utc": "2020-01-02T03:04:05Z",
        "release": 101,
        "receipt": 102,
        "verification": 103,
        "approval": 104,
        "implementation": 105,
        "inventory": 106,
        "verifier": "05",
        "non_producer": True,
    }
    value.update(changes)
    return value


def ledger(rollback=False):
    """Entirely fabricated role evidence. No GitHub access."""
    repo = "https://github.com/AdamCankaya/PhDNeural"
    pr = repo + "/pull/999999"
    comment = pr + "#issuecomment-"
    review = pr + "#pullrequestreview-"
    agents = []
    for role, ack in zip(("07", "04") if rollback else ("04", "07"), ("101", "102")):
        agents.append(dict(
            id=role, owner=role, action="synthetic", notification=comment + "100",
            ack=comment + ack, revision="a" * 40, implementation=repo + "/commit/" + "b" * 40,
            verification=review + role, reviewer="05", status="VERIFIED", dependency="",
            updated="2020-01-02",
        ))
    change = dict(
        id="GOV-2026-008" if rollback else "GOV-2026-007", title="Synthetic transfer",
        effective="2020-01-02", authority="Investigator directive", approval=comment + "104",
        source_pr=999999, revision="a" * 40, previous="1", version="2", impact="G2",
        affected=["04", "07"], requirements="Synthetic", ack_required=True,
        verification_required="Independent", dependencies="None", status="COMPLETE",
        supersedes=[], agents=agents,
        authority_review=dict(reviewer="05", revision="a" * 40, receipt=review + "107"),
    )
    return dict(version=1, changes=[change])


def trusted_reviews(rollback=False):
    change = ledger(rollback)["changes"][0]
    return [dict(change=change["id"], owner="authority", reviewer="05", revision="a" * 40,
                 subject=change["approval"], receipt=change["authority_review"]["receipt"])] + [
        dict(change=change["id"], owner=row["id"], reviewer="05", revision="a" * 40,
             subject=row["implementation"], receipt=row["verification"])
        for row in change["agents"]
    ]


class GovernanceTransferGateTests(unittest.TestCase):
    def run_gate(self, value: object, current: list[list[str]], *, exists: bool = True, evidence=None):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "BASIL/docs/agents/governance_transfer.json"
            path.parent.mkdir(parents=True)
            if evidence is not None:
                path.with_name("governance_adoption.json").write_text(json.dumps(evidence), encoding="utf-8")
            if exists:
                path.write_text(json.dumps(value, separators=(",", ":")), encoding="utf-8")
            errors: list[str] = []
            payload = path.read_bytes() if exists else b""
            digest = hashlib.sha256(payload).hexdigest() if exists else None
            with mock.patch.object(gate, "APPROVED_SHA256", digest):
                gate.validate_transfer(path, current, errors)
            return errors

    def test_absent_record_preserves_04_owner(self):
        current = rows("04")
        self.assertEqual(self.run_gate(None, current, exists=False), [])

    def test_absent_record_rejects_early_owner_change(self):
        errors = self.run_gate(None, rows("07"), exists=False)
        self.assertTrue(errors)

    def test_approved_complete_transfer_allows_07(self):
        with mock.patch.object(gate, "_trusted_records", return_value=trusted_reviews()):
            self.assertEqual(self.run_gate(receipt(), rows("07"), evidence=ledger()), [])

    def test_standalone_gate_requires_every_trusted_review(self):
        self.assertTrue(self.run_gate(receipt(), rows("07"), evidence=ledger()))
        for index in range(3):
            records = trusted_reviews()
            records[index]["revision"] = "f" * 40
            with mock.patch.object(gate, "_trusted_records", return_value=records):
                self.assertTrue(self.run_gate(receipt(), rows("07"), evidence=ledger()))
            records.pop(index)
            with mock.patch.object(gate, "_trusted_records", return_value=records):
                self.assertTrue(self.run_gate(receipt(), rows("07"), evidence=ledger()))

    def test_trusted_base_ancestry_and_readback(self):
        with mock.patch.object(gate, "TRUSTED_REVIEW_BASE", "e" * 40), \
                mock.patch.object(gate.subprocess, "run") as run, \
                mock.patch.object(gate.subprocess, "check_output", return_value=json.dumps(trusted_reviews()).encode()):
            self.assertEqual(self.run_gate(receipt(), rows("07"), evidence=ledger()), [])
            self.assertEqual(run.call_count, 2)
            run.side_effect = gate.subprocess.CalledProcessError(1, "git")
            self.assertTrue(self.run_gate(receipt(), rows("07"), evidence=ledger()))

    def test_stale_approved_digest_is_rejected(self):
        value = receipt(revision="b" * 40)
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "BASIL/docs/agents/governance_transfer.json"
            path.parent.mkdir(parents=True)
            path.write_text(json.dumps(value), encoding="utf-8")
            errors: list[str] = []
            with mock.patch.object(gate, "APPROVED_SHA256", "0" * 64):
                gate.validate_transfer(path, rows("07"), errors)
        self.assertTrue(errors)

    def test_each_evidence_reference_is_bound_to_its_approved_value(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "BASIL/docs/agents/governance_transfer.json"
            path.parent.mkdir(parents=True)
            path.with_name("governance_adoption.json").write_text(json.dumps(ledger()), encoding="utf-8")
            digest = hashlib.sha256(json.dumps(receipt()).encode()).hexdigest()
            with mock.patch.object(gate, "APPROVED_SHA256", digest):
                for field in ("release", "receipt", "verification", "approval", "implementation", "inventory"):
                    with self.subTest(field=field):
                        path.write_bytes(json.dumps(receipt(**{field: 999})).encode())
                        errors = []
                        gate.validate_transfer(path, rows("07"), errors)
                        self.assertTrue(any("pin" in error for error in errors))

    @mock.patch.object(gate, "_trusted_records", return_value=trusted_reviews())
    def test_mixed_matrix_owners_are_rejected(self, _reviews):
        current = rows("07")
        current[1][1:3] = ["04", "07"]
        self.assertTrue(self.run_gate(receipt(), current, evidence=ledger()))

    def test_duplicate_evidence_ids_are_rejected(self):
        self.assertTrue(self.run_gate(receipt(inventory=105), rows("07"), evidence=ledger()))

    def test_boolean_evidence_ids_are_rejected(self):
        self.assertTrue(self.run_gate(receipt(inventory=True), rows("07"), evidence=ledger()))

    def test_non_producer_role_is_required(self):
        self.assertTrue(self.run_gate(receipt(verifier="04"), rows("07")))

    def test_self_certification_is_rejected(self):
        self.assertTrue(self.run_gate(receipt(non_producer=False), rows("07")))

    def test_invalid_json_and_non_finite_number_are_rejected(self):
        for raw in (b"{", b'{"inventory":[NaN]}'):
            with self.subTest(raw=raw), tempfile.TemporaryDirectory() as temp:
                path = Path(temp) / "BASIL/docs/agents/governance_transfer.json"
                path.parent.mkdir(parents=True)
                path.write_bytes(raw)
                errors: list[str] = []
                with mock.patch.object(gate, "APPROVED_SHA256", hashlib.sha256(raw).hexdigest()):
                    gate.validate_transfer(path, rows("07"), errors)
                self.assertTrue(errors)

    def test_valid_rollback_requires_new_matching_evidence(self):
        rollback = receipt(change_id="GOV-2026-008", previous_owner="07", owner="04")
        with mock.patch.object(gate, "_trusted_records", return_value=trusted_reviews(True)):
            self.assertEqual(self.run_gate(rollback, rows(), evidence=ledger(True)), [])
        self.assertTrue(self.run_gate(rollback, rows(), evidence=ledger()))

    @mock.patch.object(gate, "_trusted_records", return_value=trusted_reviews())
    def test_ledger_mismatch_and_incomplete_evidence(self, _reviews):
        for key, value in (("status", "OPEN"), ("effective", "2020-01-01"),
                           ("revision", "b" * 40), ("impact", "G1")):
            data = ledger()
            data["changes"][0][key] = value
            with self.subTest(key=key):
                self.assertTrue(self.run_gate(receipt(), rows("07"), evidence=data))
        for key, value in (("reviewer", "07"), ("status", "BLOCKED"), ("ack", None)):
            data = ledger()
            data["changes"][0]["agents"][0][key] = value
            with self.subTest(key=key):
                self.assertTrue(self.run_gate(receipt(), rows("07"), evidence=data))

    @mock.patch.object(gate, "_trusted_records", return_value=trusted_reviews())
    def test_invalid_receipts_even_with_matching_digest(self, _reviews):
        for update in ({"owner": []}, {"previous_owner": {}}, {"revision": "0" * 40},
                       {"effective_utc": "2999-01-01T00:00:00Z"}, {"effective_utc": "bad"},
                       {"unknown": 1}, {"verifier": "07"}, {"verifier": "08"},
                       {"approval": 999}, {"release": 999}, {"receipt": 999},
                       {"non_producer": 1}, {"inventory": 0}, {"inventory": True}, {"inventory": 105}):
            with self.subTest(update=update):
                self.assertTrue(self.run_gate(receipt(**update), rows("07"), evidence=ledger()))

    @mock.patch.object(gate, "_trusted_records", return_value=trusted_reviews())
    def test_missing_or_unapproved_file_and_duplicate_keys(self, _reviews):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "BASIL/docs/agents/governance_transfer.json"
            path.parent.mkdir(parents=True)
            errors = []
            with mock.patch.object(gate, "APPROVED_SHA256", "b" * 64):
                gate.validate_transfer(path, rows(), errors)
            self.assertTrue(errors)
            path.write_bytes(json.dumps(receipt()).encode())
            errors = []
            gate.validate_transfer(path, rows(), errors)
            self.assertTrue(errors)
            raw = b'{"owner":"04",' + path.read_bytes()[1:]
            path.write_bytes(raw)
            path.with_name("governance_adoption.json").write_text(json.dumps(ledger()), encoding="utf-8")
            errors = []
            with mock.patch.object(gate, "APPROVED_SHA256", hashlib.sha256(raw).hexdigest()):
                gate.validate_transfer(path, rows("07"), errors)
            self.assertTrue(errors)

    def test_missing_or_duplicate_activity(self):
        for current in (rows()[:1], rows() + rows()[:1], [[], []]):
            self.assertTrue(self.run_gate(None, current, exists=False))

    def test_transfer_history_requires_the_actual_predecessor(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            path = root / cli.DOCS / "governance_transfer.json"
            path.parent.mkdir(parents=True)
            base = "b" * 40
            data = ledger()
            path.write_text(json.dumps(receipt()), encoding="utf-8")
            with mock.patch.object(cli, "git", return_value=""):
                self.assertTrue(cli.transfer_history_errors(root, data, base))
                data["changes"][0]["supersedes"] = ["GOV-2026-002"]
                self.assertEqual(cli.transfer_history_errors(root, data, base), [])
            prior = json.dumps(receipt())
            with mock.patch.object(cli, "git", side_effect=["known", prior]):
                self.assertEqual(cli.transfer_history_errors(root, data, base), [])
            data = ledger(True)
            data["changes"][0]["supersedes"] = ["GOV-2026-007"]
            rollback = receipt(previous_owner="07", owner="04", change_id="GOV-2026-008")
            path.write_text(json.dumps(rollback), encoding="utf-8")
            with mock.patch.object(cli, "git", side_effect=["known", prior]):
                self.assertTrue(cli.transfer_history_errors(root, data, base))
            rollback["effective_utc"] = "2020-01-03T00:00:00Z"
            path.write_text(json.dumps(rollback), encoding="utf-8")
            with mock.patch.object(cli, "git", side_effect=["known", prior]):
                self.assertEqual(cli.transfer_history_errors(root, data, base), [])
            path.unlink()
            with mock.patch.object(cli, "git", return_value="known"):
                self.assertTrue(cli.transfer_history_errors(root, data, base))

    def test_unauthorized_rollback_shape_is_rejected(self):
        rollback = receipt(change_id="GOV-2026-008", previous_owner="07", owner="04")
        self.assertTrue(self.run_gate(rollback, rows("04")))


if __name__ == "__main__":
    unittest.main()
