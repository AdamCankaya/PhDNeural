import hashlib
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from urllib.parse import parse_qs, urlparse

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from data.adapters.brca.inventory import (
    FIELDS, GdcInventoryClient, reconcile_file_records, recovery_digest, verify_local_files,
    verify_recovery_copy,
)
from data.adapters.brca.snapshot import encode, sha


FILE = {"access": "open", "file_name": "f", "md5sum": hashlib.md5(b"ok", usedforsecurity=False).hexdigest(),
        "file_size": 2}


class Response:
    def __init__(self, payload): self.payload = payload
    def __enter__(self): return self
    def __exit__(self, *args): pass
    def read(self): return json.dumps(self.payload).encode()


class InventoryTests(unittest.TestCase):
    def test_pagination_filters_open_and_deduplicates_cases(self):
        calls = []
        def opener(url, timeout):
            q = parse_qs(urlparse(url).query); start = int(q["from"][0]); calls.append(start)
            hits = [{**FILE, "id": str(start), "cases": [
                {"case_id":"c", "submitter_id":"TCGA-AA-0001", "samples": []}]}] if start < 2 else []
            return Response({"data": {"pagination": {"total": 2, "from": start, "count": len(hits)}, "hits": hits}})
        with tempfile.TemporaryDirectory() as d:
            snap = GdcInventoryClient(Path(d)/"snap.json", page_size=1, opener=opener).fetch()
            self.assertEqual(calls, [0, 1]); self.assertEqual(snap["unique_file_count"], 2)
            self.assertEqual(reconcile_file_records(snap["records"])["unique_participants"], 1)

    def test_rejects_controlled_and_reports_missing_or_bad_checksum(self):
        with tempfile.TemporaryDirectory() as d:
            def opener(*args, **kwargs): return Response({"data":{"pagination":{"total":1,"from":0,"count":1},"hits":[{"id":"x","access":"controlled"}]}})
            with self.assertRaises(ValueError): GdcInventoryClient(Path(d)/"x", opener=opener).fetch()
            snap={"records":[{**FILE, "id": "x"}]}
            self.assertEqual(verify_local_files(snap, Path(d)), {"missing": 1, "checksum_mismatch": 0})
            p=Path(d)/"x"; p.mkdir(); (p/"f").write_bytes(b"bad")
            self.assertEqual(verify_local_files(snap, Path(d)), {"missing": 0, "checksum_mismatch": 1})

    def test_required_size_on_receipt_and_recovery(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "x").mkdir()
            (root / "x" / "f").write_bytes(b"ok")
            row = {**FILE, "id": "x", "cases": []}
            for invalid in (None, True, -1, "2", 2.0):
                def opener(*args, **kwargs):
                    return Response({"data": {"pagination": {"total": 1, "from": 0, "count": 1},
                                              "hits": [dict(row, file_size=invalid)]}})
                with self.assertRaisesRegex(ValueError, "file size"):
                    GdcInventoryClient(root / "snap.json", opener=opener).fetch()
                with self.assertRaisesRegex(ValueError, "file size"):
                    verify_local_files({"records": [dict(row, file_size=invalid)]}, root)
            self.assertEqual(verify_local_files({"records": [row]}, root)["checksum_mismatch"], 0)
            self.assertEqual(verify_local_files({"records": [dict(row, file_size=3)]}, root),
                             {"missing": 0, "checksum_mismatch": 1})

    def test_interrupted_retrieval_restarts_from_private_checkpoint(self):
        calls = []
        def interrupted(url, timeout):
            start = int(parse_qs(urlparse(url).query)["from"][0]); calls.append(start)
            if start == 1:
                raise OSError("temporary network interruption")
            hits = [{**FILE, "id": "0", "cases": []}]
            return Response({"data": {"pagination": {"total": 2, "from": 0, "count": 1}, "hits": hits}})
        with tempfile.TemporaryDirectory() as d:
            output = Path(d) / "snap.json"
            with self.assertRaises(OSError): GdcInventoryClient(output, page_size=1, opener=interrupted).fetch()
            self.assertTrue(Path(str(output) + ".checkpoint").is_file())
            def resumed(url, timeout):
                start = int(parse_qs(urlparse(url).query)["from"][0]); calls.append(start)
                hits = [{**FILE, "id": str(start), "cases": []}]
                return Response({"data": {"pagination": {"total": 2, "from": start, "count": 1}, "hits": hits}})
            snapshot = GdcInventoryClient(output, page_size=1, opener=resumed).fetch()
            self.assertEqual(snapshot["unique_file_count"], 2)
            self.assertEqual(calls, [0, 1, 1])
            self.assertFalse(Path(str(output) + ".checkpoint").exists())

    def test_rejects_duplicate_page_records_and_non_tcga_participants(self):
        def opener(url, timeout):
            start = int(parse_qs(urlparse(url).query)["from"][0])
            hits = [{**FILE, "id": "same", "cases": []}]
            return Response({"data": {"pagination": {"total": 2, "from": start, "count": 1}, "hits": hits}})
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(RuntimeError): GdcInventoryClient(Path(d)/"snap.json", page_size=1, opener=opener).fetch()
        counts = reconcile_file_records([{"cases": [{"case_id": "a", "submitter_id": "NOT-A-TCGA-ID"}]}])
        self.assertEqual(counts, {"unique_cases": 1, "unique_participants": 0})

    def test_rejects_non_advancing_page_and_incomplete_relationships(self):
        with tempfile.TemporaryDirectory() as d:
            def wrong_offset(url, timeout):
                return Response({"data": {"pagination": {"total": 1, "from": 1, "count": 1},
                                          "hits": [{**FILE, "id": "x", "cases": []}]}})
            with self.assertRaisesRegex(ValueError, "pagination"):
                GdcInventoryClient(Path(d) / "inventory.json", opener=wrong_offset).fetch()
            def bad_case(url, timeout):
                return Response({"data": {"pagination": {"total": 1, "from": 0, "count": 1},
                                          "hits": [{**FILE, "id": "x", "cases": [{}]}]}})
            with self.assertRaisesRegex(ValueError, "relationships"):
                GdcInventoryClient(Path(d) / "bad.json", opener=bad_case).fetch()

    def test_rejects_corrupt_checkpoint_and_unsafe_file_name(self):
        with tempfile.TemporaryDirectory() as d:
            output = Path(d) / "inventory.json"
            client = GdcInventoryClient(output)
            client.checkpoint.write_text('{"broken": true}', encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "checkpoint"):
                client.fetch()
            snap = {"records": [{**FILE, "id": "x", "file_name": "../escape", "md5sum": "0" * 32}]}
            with self.assertRaisesRegex(ValueError, "file name"):
                verify_local_files(snap, Path(d))
            snap["records"][0]["file_name"] = "safe.tsv"
            snap["records"][0]["md5sum"] = "invalid"
            with self.assertRaisesRegex(ValueError, "checksum"):
                verify_local_files(snap, Path(d))
            client.checkpoint.write_text('{"records": null}', encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "checkpoint"):
                client.fetch()

    def test_reconciliation_rejects_malformed_relationships(self):
        for rows in [None, [{"cases": None}], [{"cases": [None]}],
                     [{"cases": [{"case_id": 1}]}]]:
            with self.assertRaises(ValueError):
                reconcile_file_records(rows)

    def test_rejects_contradictory_case_identities(self):
        original = {"case_id": "a", "submitter_id": "TCGA-AA-0001"}
        for change in ({"case_id": "b"}, {"submitter_id": "TCGA-AA-0002"}):
            with self.assertRaisesRegex(ValueError, "Conflicting"):
                reconcile_file_records([{"cases": [original]}, {"cases": [{**original, **change}]}])

    def test_revalidate_resumed_rows_even_with_matching_digest(self):
        with tempfile.TemporaryDirectory() as d:
            client = GdcInventoryClient(Path(d) / "fixture.json", opener=self.fail)
            for change in ({"cases": [{}]}, {"file_id": "other"}, {"access": "controlled"}):
                row = {**FILE, "id": "x", "cases": [], **change}
                state = dict(fields=FIELDS, next_offset=1, reported_total=1, records={"x": row})
                client.checkpoint.write_bytes(encode({**state, "sha256": sha(encode(state))}))
                with self.assertRaises(ValueError):
                    client.fetch()
                self.assertFalse(client.output.exists())

    def test_recovery_digest_binds_all_paths_bytes_and_entry_types(self):
        with tempfile.TemporaryDirectory() as temporary:
            parent = Path(temporary).resolve()
            source = parent / "source"
            source.mkdir()
            with self.assertRaises(ValueError):
                recovery_digest(source)
            for name in ("metadata.json", "audit.json", "receipt"):
                (source / name).write_bytes(b"demo")
            trusted = recovery_digest(source)
            for bad in (None, True, "", trusted[:-1], "0" * 64):
                with self.assertRaises(ValueError):
                    verify_recovery_copy(source, bad)
            copy = shutil.copytree(source, parent / "copy")
            self.assertEqual(recovery_digest(copy), trusted)
            # Exercise a nonportable name on every platform without creating a device.
            from unittest.mock import patch
            with patch("data.adapters.brca.inventory._safe_component", return_value=False):
                with self.assertRaisesRegex(ValueError, "Unsafe recovery"):
                    recovery_digest(copy)
            entry = copy / "receipt"
            entry.write_bytes(b"edit")
            self.assertNotEqual(recovery_digest(copy), trusted)
            entry.write_bytes(b"demo")
            entry.rename(copy / "other")
            self.assertNotEqual(recovery_digest(copy), trusted)
            entry.hardlink_to(source / "receipt")
            with self.assertRaisesRegex(ValueError, "Linked"):
                recovery_digest(copy)

    def test_file_checks_reject_aliases_and_duplicate_ids(self):
        with tempfile.TemporaryDirectory() as temporary:
            row = {**FILE, "id": "x", "file_name": "a.tsv", "md5sum": "0" * 32}
            for field in ("id", "file_name"):
                for alias in ("..", "", "a/b", "a\\b", "alternate:stream", "NUL", "a."):
                    with self.subTest(field=field, alias=alias), self.assertRaises(ValueError):
                        verify_local_files({"records": [{**row, field: alias}]}, Path(temporary))
            with self.assertRaisesRegex(ValueError, "Duplicate"):
                verify_local_files({"records": [row, row]}, Path(temporary))
            for invalid in ({"reported_total": True}, {"unique_file_count": 2},
                            {"access": "controlled"}, {"records": [dict(row, access="controlled")]}):
                with self.assertRaises(ValueError):
                    verify_local_files({"records": [row], **invalid}, Path(temporary))


if __name__ == "__main__": unittest.main()
