"""A1/A2 offline integration tests. No patient data, network or model fitting."""
import copy
import hashlib
import io
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from urllib.parse import parse_qs, urlparse
from uuid import UUID

BASIL = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(BASIL / "src"), str(BASIL / "scripts")]
import audit_brca_preview as cli  # noqa: E402
import verify_brca_source as boundary  # noqa: E402
from data.adapters.brca import assay, inventory, provenance, snapshot  # noqa: E402
from data.adapters.brca.fixture_parent import fixture_parent, verify_fixture_parent  # noqa: E402
from data.adapters.brca.endpoint import EXPERIMENT  # noqa: E402
from data.adapters.brca.feasibility import (  # noqa: E402
    candidates, flow, follow_up_screen, precision, select, valid_time,
)


def uid(number):
    return str(UUID(int=number))


def synthetic_tsv():
    return b"\n".join([
        b"# gene-model: GENCODE v36", assay.HEADER, *assay.SUMMARY,
        b"ENSG00000000001.1\tX\tgene\t0\t0\t0\t250000\t0\t0",
        b"ENSG00000000002.1\tY\tgene\t0\t0\t0\t750000\t0\t0",
    ])


def pair(i, label="N0"):
    participant = f"TCGA-ZZ-{i:04}"
    case_id = uid(100 + i)
    sample_name = participant + "-01A"
    aliquot = dict(aliquot_id=uid(200 + i), submitter_id=sample_name + "-fixture")
    sample = dict(sample_id=uid(300 + i), submitter_id=sample_name, sample_type="Primary Tumor",
                  tissue_type="Tumor", tumor_descriptor="Primary", preservation_method="OCT",
                  portions=[dict(analytes=[dict(aliquots=[aliquot])])])
    diagnosis = dict(diagnosis_id=uid(400 + i), diagnosis_is_primary_disease=True,
                     classification_of_tumor="primary", days_to_diagnosis=0, morphology="8500/3",
                     tissue_or_organ_of_origin="Breast, NOS", prior_treatment="No",
                     ajcc_staging_system_edition="7th", ajcc_pathologic_n=label,
                     ajcc_pathologic_stage="Stage IIA")
    parent = dict(case_id=case_id, submitter_id=participant, project={"project_id": snapshot.PROJECT})
    case = dict(parent, id=case_id, samples=[sample], diagnoses=[diagnosis],
                index_date="Diagnosis", tissue_source_site={"code": "ZZ"})
    entity = dict(case_id=case_id, entity_type="aliquot", entity_id=aliquot["aliquot_id"],
                  entity_submitter_id=aliquot["submitter_id"])
    data = synthetic_tsv()
    row = dict(id=uid(i), file_id=uid(i), state="released", access="open", data_format="TSV",
               experimental_strategy="RNA-Seq", data_type=snapshot.KIND, cases=[parent],
               associated_entities=[entity], file_name="fixture.tsv", file_size=len(data),
               md5sum=hashlib.md5(data, usedforsecurity=False).hexdigest(),
               analysis=dict(workflow_type=snapshot.WORKFLOW, workflow_version="fixture"))
    return case, row


class ResearchTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve() / "research" / "fixture"
        self.root.mkdir(parents=True)
        self.case, self.row = pair(1)
        self.sample = self.case["samples"][0]
        self.dx = self.case["diagnoses"][0]

    def test_metadata_recovery_and_offline_integrity(self):
        calls = []
        interrupted = True

        def response(url, limit):
            if url.endswith("status"):
                return snapshot.encode({"data_release": "fixture"})
            q = parse_qs(urlparse(url).query)
            ep = urlparse(url).path.strip("/")
            start = int(q["from"][0])
            calls.append((ep, start))
            if ep == "files":
                self.assertIn({"op": "in", "content": {"field": "access", "value": ["open"]}},
                              json.loads(q["filters"][0])["content"])
                if start and interrupted:
                    raise OSError("stopped")
            record = pair(start + 1)[int(ep == "files")]
            return snapshot.encode({"data": {"hits": [record], "pagination": {
                "from": start, "count": 1, "total": 2}}})

        with patch.object(snapshot, "retrieve", response):
            with self.assertRaises(OSError):
                snapshot.metadata(self.root, size=1)
            interrupted = False
            cases, files = snapshot.metadata(self.root, size=1)
            self.assertEqual(calls.count(("files", 0)), 1)
            self.assertEqual(len(assay.link(cases, files)), 2)
        with patch.object(snapshot, "retrieve", side_effect=AssertionError("network")):
            self.assertEqual(snapshot.metadata(self.root, True, 1), (cases, files))
            (self.root / "cases-0.json").write_bytes(b"corrupted")
            with self.assertRaises(ValueError):
                snapshot.metadata(self.root, True, 1)

    def test_reject_bad_pagination_and_schema(self):
        for key, value in [("from", 1), ("count", 2), ("total", 0)]:
            meta = {"from": 0, "count": 1, "total": 1, key: value}
            with tempfile.TemporaryDirectory() as tmp, patch.object(
                snapshot, "retrieve", side_effect=[
                    b'{"data_release":"test"}', b'{"data_release":"test"}',
                    snapshot.encode({"data": {"hits": [self.case], "pagination": meta}}),
                ]
            ), self.assertRaises(ValueError):
                snapshot.metadata(Path(tmp))

    def test_download_restart_missing_and_corruption(self):
        def fetch(url, size):
            return synthetic_tsv()

        with self.assertRaises(ValueError):
            assay.acquire(self.root, self.row, offline=True)
        with self.assertRaises(OSError):
            assay.acquire(self.root, self.row, get=lambda *_: self.fail_download())
        with self.assertRaises(ValueError):
            assay.acquire(self.root, self.row, get=lambda *_: b"x" * len(synthetic_tsv()))
        receipt = assay.acquire(self.root, self.row, get=fetch)
        self.assertEqual(receipt, assay.acquire(self.root, self.row, offline=True))
        self.assertEqual(receipt, assay.acquire(self.root, self.row, get=None))
        path = next(self.root.rglob("*.tsv"))
        with self.assertRaises(FileExistsError):
            snapshot.archive(path, b"replacement")
        self.assertEqual(path.read_bytes(), synthetic_tsv())
        path.write_bytes(b"truncated")
        with self.assertRaises(ValueError):
            assay.acquire(self.root, self.row, offline=True)

    @staticmethod
    def fail_download():
        raise OSError("connection interrupted")

    def test_reject_unverified_assay(self):
        for changed in [dict(access="controlled"), dict(data_format="BAM"), dict(file_id="../escape"),
                        dict(md5sum=None), dict(state="revoked"), dict(analysis={}),
                        dict(file_size=-1), dict(file_size=16_000_001), dict(file_size=True)]:
            with self.assertRaises(ValueError):
                assay.acquire(self.root, dict(self.row, **changed), get=None)

    def test_receipt_origin_is_strictly_bound_before_use_or_rewrite(self):
        """Fabricated GDC listing and bytes. No replacement retrieval is permitted."""
        data = synthetic_tsv()
        original = assay.acquire(self.root, self.row, get=lambda *_: data)
        stamp = next(self.root.rglob("*.receipt"))
        path = next(self.root.rglob("*.tsv"))
        stamped = stamp.read_bytes()
        self.assertEqual(original["origin"], "GDC")
        self.assertEqual(original["url"], snapshot.API + "data/" + self.row["file_id"])

        def no_fetch(*args):
            self.fail("Unexpected replacement download")

        altered = {
            "absent": {k: v for k, v in original.items() if k != "origin"},
            "empty": dict(original, origin=""),
            "synthetic": dict(original, origin="synthetic"),
            "unknown": dict(original, origin="unverified"),
            "null": dict(original, origin=None),
            "malformed_time": dict(original, retrieved_utc="not-a-time"),
            "naive_time": dict(original, retrieved_utc="2026-01-01T00:00:00"),
            "other_source": dict(original, url="https://example.invalid/other"),
            "wrong_workflow": dict(original, workflow={}),
            "extra": dict(original, approved=True),
            "wrong_type": dict(original, size=float(original["size"])),
            "malformed": [],
        }
        for offline in (True, False):
            with self.subTest(offline=offline, case="valid"):
                self.assertEqual(assay.acquire(self.root, self.row, offline, no_fetch), original)
            for name, forged in altered.items():
                with self.subTest(offline=offline, case=name):
                    raw = snapshot.encode(forged)
                    stamp.write_bytes(raw)
                    with (patch.object(assay, "read_file", side_effect=AssertionError("TSV used")),
                          patch.object(assay, "archive", side_effect=AssertionError("rewrite")),
                          self.assertRaises(ValueError)):
                        assay.acquire(self.root, self.row, offline, no_fetch)
                    self.assertEqual(stamp.read_bytes(), raw)
                    self.assertEqual(path.read_bytes(), data)
                    stamp.write_bytes(stamped)
            with self.subTest(offline=offline, case="wrong_digest"):
                stamp.write_bytes(snapshot.encode(dict(original, sha256="0" * 64)))
                with self.assertRaisesRegex(ValueError, "receipt mismatch"):
                    assay.acquire(self.root, self.row, offline, no_fetch)
                stamp.write_bytes(stamped)
            with self.subTest(offline=offline, case="orphan"):
                stamp.unlink()
                with self.assertRaisesRegex(ValueError, "Missing file receipt"):
                    assay.acquire(self.root, self.row, offline, no_fetch)
                self.assertFalse(stamp.exists())
                self.assertEqual(path.read_bytes(), data)
                stamp.write_bytes(stamped)

    def test_replacement_between_validation_and_open_rejected(self):
        data = synthetic_tsv()
        assay.acquire(self.root, self.row, get=lambda *_: data)
        for suffix in ("receipt", "tsv"):
            with self.subTest(suffix=suffix):
                target = next(self.root.rglob("*." + suffix))
                replacement = target.with_suffix(".other")
                replacement.write_bytes(target.read_bytes())
                real_open = assay.os.open

                def swap_then_open(name, flags):
                    if Path(name) == target and replacement.exists():
                        replacement.replace(target)
                    return real_open(name, flags)

                with (patch.object(assay.os, "open", side_effect=swap_then_open),
                      self.assertRaisesRegex(ValueError, "changed before read")):
                    assay.acquire(self.root, self.row, offline=True)

    def test_oversized_response_is_bounded(self):
        class Stream(io.BytesIO):
            def read(self, size=-1):
                self.requested = size
                return super().read(size)
        stream = Stream(b"abcd")
        with self.assertRaises(ValueError):
            snapshot.retrieve("fixture", 2, opener=lambda *a, **kw: stream)
        self.assertEqual(stream.requested, 3)

    def test_validate_actual_gene_fields(self):
        data = synthetic_tsv()
        axis = assay.gene_axis(data)
        self.assertEqual(len(axis), 2)
        with self.assertRaises(ValueError):
            assay.gene_axis(data, axis[::-1])
        for old, new in [(b"250000", b"nan"), (b"750000", b"inf"), (b"250000", b"-1"),
                         (b"750000", b"0"), (b"02.1", b"01.1"), (b"v36", b"v37"),
                         (b"tpm_unstranded", b"stage"), (b"ENSG", b"bad")]:
            with self.assertRaises(ValueError):
                assay.gene_axis(data.replace(old, new))

    def test_identifiers_and_cardinality(self):
        for cases, rows in [([self.case] * 2, [self.row]), ([self.case], [self.row] * 2),
                            ([dict(self.case, submitter_id="bad")], [self.row]),
                            ([self.case], [dict(self.row, associated_entities=[])]),
                            ([self.case], [dict(self.row, cases=self.row["cases"] * 2)])]:
            with self.assertRaises(ValueError):
                assay.link(cases, rows)
        self.row["associated_entities"][0]["case_id"] = uid(999)
        with self.assertRaises(ValueError):
            assay.link([self.case], [self.row])

    def test_no_substitution_after_treatment_timing_conflict(self):
        self.dx["treatments"] = [{"days_to_treatment_start": 3}]
        case, sample, aliquot, file = assay.link([self.case], [self.row])[0]

        def candidate(rank, procurement):
            return (case, dict(sample, sample_id=uid(rank), days_to_sample_procurement=procurement,
                               days_to_collection=6),
                    dict(aliquot, aliquot_id=uid(200 + rank)), dict(file, file_id=uid(500 + rank)))

        first, alternate = candidate(1, 4), candidate(2, 2)
        for label in ("N0", "N1"):
            self.dx["ajcc_pathologic_n"] = label
            self.assertEqual(flow([case], [alternate])["counts"]["eligible"], 1)
            for rows in ([first, alternate], [alternate, first]):
                with self.subTest(label=label, first_ranked_input=rows[0] is first):
                    result = flow([case], rows)
                    decision, = result["decisions"]
                    self.assertEqual(decision["sample_id"], uid(1))
                    self.assertEqual(decision["decision"], "timing_conflict")
                    self.assertEqual(result["counts"]["eligible"], 0)

    def test_deterministic_eligible_specimen(self):
        row, = assay.link([self.case], [self.row])
        other = copy.deepcopy(row)
        other[1]["sample_id"] = uid(1)
        for shuffled in ([row, other], [other, row]):
            self.assertIs(select(shuffled)[self.case["case_id"]], other)
        self.dx["ajcc_pathologic_n"] = "NX"
        self.assertIs(select([row, other])[self.case["case_id"]], other)
        for changes in [dict(sample_type="Solid Tissue Normal"), dict(preservation_method="FFPE"),
                        dict(tumor_descriptor="Metastatic"), dict(submitter_id="bad")]:
            self.assertFalse(select([(row[0], dict(row[1], **changes), *row[2:])]))

    def test_dates_are_never_imputed_from_receipt(self):
        self.assertTrue(valid_time({"days_to_collection": 600}, self.dx))
        for day in [-1, True, "1", float("nan"), 601]:
            self.assertFalse(valid_time({"days_to_collection": 600,
                                         "days_to_sample_procurement": day}, self.dx))
        self.dx["treatments"] = [{"days_to_treatment_start": 1}]
        self.assertFalse(valid_time({"days_to_sample_procurement": 2}, self.dx))
        self.dx["treatments"] = [{"days_to_treatment_start": -1}]
        self.assertFalse(valid_time({}, self.dx))

    def test_eligible_join_requires_verified_receipts(self):
        cohort = flow([self.case], assay.link([self.case], [self.row]))
        receipt = assay.acquire(self.root, self.row, get=lambda *_: synthetic_tsv())
        for group in [[], [receipt, receipt], [dict(receipt, status="failed")]]:
            with self.assertRaises(ValueError):
                cli.bind_receipts(cohort, group, [self.row])
        cli.bind_receipts(cohort, [receipt], [self.row])
        self.assertEqual(cohort["decisions"][0]["assay_sha256"], receipt["sha256"])

    def test_exclusion_flow(self):
        cases, files = zip(*(pair(i, n) for i, n in enumerate(["N0", "N1mi", "NX", "N2", "N1"], 1)))
        cases[3]["diagnoses"] *= 2
        cases[4]["diagnoses"][0]["prior_treatment"] = "Yes"
        result = flow(cases, assay.link(cases, files))
        self.assertEqual(result["classes"]["nodal7"], {"pN0": 1, "pN1-3": 1})
        self.assertEqual(result["counts"], dict(eligible=2, unknown_n=1,
                                               ambiguous_or_missing_index=1, prior_treatment_or_unknown=1))
        self.assertEqual(sum(result["counts"].values()), 5)

    def test_alternative_stage_and_unknown_values(self):
        self.assertEqual(dict(candidates(self.dx))["stage7"], "II")
        for raw in [None, "Stage X", "T2", "Stage I/II", "Stage 0"]:
            self.assertNotIn("stage7", dict(candidates(dict(self.dx, ajcc_pathologic_stage=raw))))
        self.dx["ajcc_staging_system_edition"] = "6th"
        self.assertEqual(dict(candidates(self.dx)), {"stage67": "II", "nodal67": "pN0"})

    def test_precision_worksheet(self):
        sheet = json.loads((EXPERIMENT / "precision_worksheet.json").read_bytes())
        for row in sheet.values():
            if isinstance(row, dict):
                self.assertEqual(row, precision(row["eligible"]))
        self.assertIsNone(precision([116, 500])["largest_k"])
        self.assertEqual(precision([117, 500])["largest_k"], 4)
        self.assertEqual(precision([125, 500])["largest_k"], 5)

    def test_public_summary_ignores_no_unreviewed_fields(self):
        for counts in [{"sample_id": 100}, {"cases": "private"}, {"cases": -1}, {"cases": True}]:
            with self.assertRaises(ValueError):
                cli.summary(counts)
        self.assertEqual(cli.summary({"cases": 100, "eligible": 60, "pN0": 1, "pN1-3": 59}),
                         {"cases": 100})
        with self.assertRaises(ValueError):
            cli.snapshot_dir("../elsewhere")

    def test_private_manifest_replays_without_network(self):
        data = synthetic_tsv()
        axis_digest = snapshot.sha(b"\n".join(assay.gene_axis(data)))
        assay.acquire(self.root, self.row, get=lambda *_: data)
        (self.root / "metadata.json").write_bytes(b'{"release":"fixture"}')
        project = {"pagination": {"total": 1}, "aggregations": {"data_category": {"buckets": []}}}
        with (patch.object(cli, "metadata", return_value=([self.case], [self.row])),
              patch.object(cli, "dictionaries", return_value={}),
              patch.object(cli, "project_totals", return_value=(project, {})),
              patch.object(cli, "PRIVATE", self.root.parent.parent),
              patch.object(cli, "AXIS", axis_digest), self.simulated_source(axis_digest),
              patch.object(snapshot, "retrieve", side_effect=AssertionError("network"))):
            self.assertEqual(cli.audit(self.root, "acquire"), {})
            self.assertEqual(cli.audit(self.root, "replay"), {})
            original = json.loads((self.root / "audit.json").read_bytes())
            evidence = original["evidence"]
            lineage = evidence["lineage"]
            self.assertIsNone(boundary.verify_audit_parent(self.root.name, lineage))
            for change in ({"authorization": "approved"}, {"authorization": None},
                           {"authorization": dict(lineage["authorization"], research_split=True)},
                           {"approved": True}, {"records": []}, {"parent_artifact_ids": []}):
                with self.assertRaises(ValueError):
                    boundary.verify_audit_parent(self.root.name, dict(lineage, **change))
            # Even a matching forged manifest and caller must fail independent replay.
            forged = copy.deepcopy(original)
            fake = forged["evidence"]["lineage"]
            fake["records"][0]["source_checksums"]["expression"] = "0" * 64
            path = self.root / "audit.json"
            path.write_bytes(snapshot.encode(forged))
            with self.assertRaises(ValueError):
                boundary.verify_audit_parent(self.root.name, fake)
            path.write_bytes(snapshot.encode(original))
            with patch.object(boundary, "audit", side_effect=lambda *_: path.write_bytes(b"{}")):
                with self.assertRaises(ValueError):
                    boundary.verify_audit_parent(self.root.name, lineage)
            path.write_bytes(snapshot.encode(original))
            record = evidence["lineage"]["records"][0]
            self.assertEqual(set(record), set(provenance.POLICY["source_record_fields"]))
            for field, fake in [
                ("is_synthetic", True), ("data_origin", "synthetic"), ("synthetic_record_count", 1),
                ("measurement_origin", "synthetic"), ("label_origin", "median_split"),
                ("label", "pN1-3"), ("fallback_used", True), ("split_version", "other"),
                ("endpoint_version", "stale"), ("snapshot_id", "unknown"),
                ("source_checksums", {}), ("parent_artifact_ids", []),
            ]:
                altered = copy.deepcopy(evidence)
                altered["lineage"]["records"][0][field] = fake
                with self.assertRaises(ValueError):
                    provenance._compare_replay(altered, evidence)
            mixed = copy.deepcopy(evidence)
            mixed["lineage"]["records"].append(dict(record, is_synthetic=True))
            with self.assertRaises(ValueError):
                provenance._compare_replay(mixed, evidence)
            self.dx["ajcc_pathologic_n"] = "N1mi"
            with self.assertRaises(ValueError):
                cli.audit(self.root, "replay")

    def test_synthetic_backup_restore_exact_inventory_and_offline_replay(self):
        """A fabricated snapshot can be copied, restored and verified offline."""
        data = synthetic_tsv()
        axis_digest = snapshot.sha(b"\n".join(assay.gene_axis(data)))
        assay.acquire(self.root, self.row, get=lambda *_: data)
        (self.root / "metadata.json").write_bytes(b'{"release":"fixture"}')
        project = {"pagination": {"total": 1}, "aggregations": {"data_category": {"buckets": []}}}
        with (patch("socket.create_connection", side_effect=AssertionError("network")),
              patch.object(cli, "metadata", return_value=([self.case], [self.row])),
              patch.object(cli, "dictionaries", return_value={}),
              patch.object(cli, "project_totals", return_value=(project, {})),
              patch.object(cli, "PRIVATE", self.root.parent.parent),
              patch.object(cli, "AXIS", axis_digest), self.simulated_source(axis_digest),
              patch.object(snapshot, "retrieve", side_effect=AssertionError("network"))):
            self.assertEqual(cli.audit(self.root, "acquire"), {})
            # Seal the completed original, before either copy. Keep the pin outside both.
            trusted = inventory.recovery_digest(self.root)
            lineage = json.loads((self.root / "audit.json").read_bytes())["evidence"]["lineage"]
            work = self.root.parent.parent
            backup = work / "backup"
            restored = work / "restore" / "research" / self.root.name
            shutil.copytree(self.root, backup)
            inventory.verify_recovery_copy(backup, trusted)
            shutil.copytree(backup, restored)
            inventory.verify_recovery_copy(restored, trusted)
            with patch.object(cli, "PRIVATE", restored.parent.parent):
                self.assertIsNone(boundary.verify_audit_parent(restored.name, lineage))
            inventory.verify_recovery_copy(restored, trusted)
            inventory.verify_recovery_copy(self.root, trusted)

            # Never recreate missing evidence or use the restored copy as its own anchor.
            for i, mutate in enumerate((
                lambda p: (p / "metadata.json").write_bytes(b"altered"),
                lambda p: (p / "extra").write_bytes(b"unexpected"),
                lambda p: next((p / "star").glob("*.tsv")).unlink(),
                lambda p: (p / "audit.json").unlink(),
            )):
                with self.subTest(damage=i):
                    damaged = shutil.copytree(backup, work / f"damaged-{i}")
                    mutate(damaged)
                    with self.assertRaisesRegex(ValueError, "Missing recovery|inventory mismatch"):
                        inventory.verify_recovery_copy(damaged, trusted)

    def simulated_source(self, axis_digest):
        # Test-only trust root for independently fabricated records, never a CLI option.
        policy = copy.deepcopy(provenance.POLICY)
        policy["source_policy"].update(release="fixture", snapshot_id=snapshot.sha(
            snapshot.encode([self.case, self.row])))
        policy["source_checksums"].update(
            dictionary_set=snapshot.sha(snapshot.encode({})), gene_axis=axis_digest,
            project_facets=snapshot.sha(snapshot.encode({"data_category": {"buckets": []}})))
        digest = snapshot.sha(snapshot.encode(policy))
        anchor = patch.object(provenance, "POLICY_SHA", digest)
        anchor.start()
        self.addCleanup(anchor.stop)
        return patch.dict(provenance.POLICY, policy)

    def test_forged_origin_and_label(self):
        project = {"aggregations": {"data_category": {"buckets": []}}}
        with self.simulated_source("independent"):
            provenance.verify_source([self.case], [self.row], "fixture", {}, project)
            for fake in [dict(self.row, md5sum="0"*32), dict(self.row, is_synthetic=True)]:
                with self.assertRaises(ValueError):
                    provenance.verify_source([self.case], [fake], "fixture", {}, project)
            joined = flow([self.case], assay.link([self.case], [self.row]))
            joined["decisions"][0]["labels"]["nodal7"] = "pN1-3"
            with self.assertRaises(ValueError):
                provenance.lineage([self.case], [self.row], joined)
            self.dx["ajcc_pathologic_n"] = "N2"
            with self.assertRaises(ValueError):
                provenance.verify_source([self.case], [self.row], "fixture", {}, project)

    def test_fixture_identity_and_contamination(self):
        example = json.loads((EXPERIMENT / "synthetic.json").read_bytes())
        fixture = provenance.POLICY["fixture_policy"]
        self.assertIn("INELIGIBLE", provenance.verify_fixture(example, fixture))
        for change in [dict(data_origin="real_patient"), dict(label_origin="GDC"),
                       dict(snapshot_id="forged"), dict(is_synthetic=False)]:
            with self.assertRaises(ValueError):
                provenance.verify_fixture(example, dict(fixture, **change))
        for change in [dict(is_synthetic=False), dict(label_origin="real_patient"),
                       dict(tpm_unstranded=[1.0, 2.0])]:
            altered = copy.deepcopy(example)
            altered["examples"][0].update(change)
            with self.assertRaises(ValueError):
                provenance.verify_fixture(altered, fixture)
        with self.assertRaises(ValueError):
            cli.audit(self.root, "replay")

    def test_exact_development_parent(self):
        example = json.loads((EXPERIMENT / "synthetic.json").read_bytes())
        fixture = provenance.POLICY["fixture_policy"]
        parent = fixture_parent(example, fixture)
        verified = verify_fixture_parent(example, fixture, parent)
        self.assertEqual(verified["warning"], fixture["warning"])
        self.assertEqual(verified["parent_artifact_ids"], [
            fixture["snapshot_id"], provenance.POLICY["endpoint_sha256"], provenance.POLICY_SHA])
        self.assertIsNot(verified, parent)
        for key in parent:
            altered = parent.copy()
            del altered[key]
            with self.assertRaises(ValueError):
                verify_fixture_parent(example, fixture, altered)
        for key, value in (("scientific_evidence", True), ("research_training", True),
                           ("research_split", 0), ("scientific_release", True), ("warning", ""),
                           ("snapshot_id", "fake"), ("fallback_used", True), ("approved", True),
                           ("parent_artifact_ids", parent["parent_artifact_ids"][::-1])):
            with self.assertRaises(ValueError):
                verify_fixture_parent(example, fixture, dict(parent, **{key: value}))
        for field in parent["records"][0]:
            altered = copy.deepcopy(parent)
            altered["records"][0][field] = "0" * 64
            with self.assertRaises(ValueError):
                verify_fixture_parent(example, fixture, altered)
        for key, value in (("label", "pN1-3"), ("tpm_unstranded", [2.26, 0])):
            changed = copy.deepcopy(example)
            changed["examples"][0][key] = value
            with self.assertRaises(ValueError):
                verify_fixture_parent(changed, fixture, parent)

    def test_diagnosis_conflicts_and_steering_fields(self):
        linked = assay.link([self.case], [self.row])
        before = flow([self.case], linked)
        self.case["demographic"] = {"vital_status": "Dead", "days_to_death": 5}
        self.dx["days_to_last_follow_up"] = 700
        after = flow([self.case], linked)
        self.assertNotEqual(before.pop("ascertainment"), after.pop("ascertainment"))
        self.assertEqual(after, before)
        self.dx["days_to_diagnosis"] = False
        self.assertEqual(flow([self.case], linked)["counts"]["eligible"], 0)

    def test_censoring_is_never_negative(self):
        self.assertEqual(follow_up_screen({"days_to_last_follow_up": 1824},
                                         {"vital_status": "Alive"}), "unresolved")
        self.assertEqual(follow_up_screen({}, {"vital_status": "Dead", "days_to_death": -1}),
                         "unresolved")
        self.assertEqual(follow_up_screen({}, {"vital_status": "Dead", "days_to_death": 1825}),
                         "death_by_horizon")
        self.assertEqual(follow_up_screen({"days_to_last_follow_up": 1825},
                                         {"vital_status": "Alive"}), "observed_beyond")

    def test_changed_dictionary_rejected(self):
        with patch.object(snapshot, "page", return_value=({"properties": {}}, {})):
            with self.assertRaises(ValueError):
                snapshot.dictionaries(self.root, True)

    def test_project_totals_crosscheck(self):
        data = {"pagination": {"total": 19}, "hits": [], "aggregations": {
            "access": {"buckets": [{"key": "controlled", "doc_count": 22},
                                   {"key": "open", "doc_count": 19}]},
            "data_category": {"buckets": [{"doc_count": 19}]},
        }}
        with patch.object(snapshot, "page", return_value=({"data": data}, {})):
            self.assertEqual(snapshot.project_totals(self.root, True)[0], data)
            data["pagination"]["total"] = 22
            with self.assertRaises(ValueError):
                snapshot.project_totals(self.root, True)
