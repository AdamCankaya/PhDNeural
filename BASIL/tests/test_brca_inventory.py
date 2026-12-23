import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path
from urllib.parse import parse_qs, urlparse

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from data.adapters.brca.inventory import GdcInventoryClient, reconcile_file_records, verify_local_files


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
            return Response({"data": {"pagination": {"total": 2}, "hits": [
                {"id": str(start), "access": "open", "cases": [{"case_id":"c", "submitter_id":"TCGA-AA-0001"}]}] if start < 2 else []}})
        with tempfile.TemporaryDirectory() as d:
            snap = GdcInventoryClient(Path(d)/"snap.json", page_size=1, opener=opener).fetch()
            self.assertEqual(calls, [0, 1]); self.assertEqual(snap["unique_file_count"], 2)
            self.assertEqual(reconcile_file_records(snap["records"])["unique_participants"], 1)

    def test_rejects_controlled_and_reports_missing_or_bad_checksum(self):
        with tempfile.TemporaryDirectory() as d:
            def opener(*args, **kwargs): return Response({"data":{"pagination":{"total":1},"hits":[{"id":"x","access":"controlled"}]}})
            with self.assertRaises(ValueError): GdcInventoryClient(Path(d)/"x", opener=opener).fetch()
            snap={"records":[{"id":"x","file_name":"f","md5sum":hashlib.md5(b"ok").hexdigest()}]}
            self.assertEqual(verify_local_files(snap, Path(d)), {"missing": 1, "checksum_mismatch": 0})
            p=Path(d)/"x"; p.mkdir(); (p/"f").write_bytes(b"bad")
            self.assertEqual(verify_local_files(snap, Path(d)), {"missing": 0, "checksum_mismatch": 1})

    def test_interrupted_retrieval_restarts_from_private_checkpoint(self):
        calls = []
        def interrupted(url, timeout):
            start = int(parse_qs(urlparse(url).query)["from"][0]); calls.append(start)
            if start == 1:
                raise OSError("temporary network interruption")
            return Response({"data": {"pagination": {"total": 2}, "hits": [
                {"id": "0", "access": "open", "cases": []}]}})
        with tempfile.TemporaryDirectory() as d:
            output = Path(d) / "snap.json"
            with self.assertRaises(OSError): GdcInventoryClient(output, page_size=1, opener=interrupted).fetch()
            self.assertTrue(Path(str(output) + ".checkpoint").is_file())
            def resumed(url, timeout):
                start = int(parse_qs(urlparse(url).query)["from"][0]); calls.append(start)
                return Response({"data": {"pagination": {"total": 2}, "hits": [
                    {"id": str(start), "access": "open", "cases": []}]}})
            snapshot = GdcInventoryClient(output, page_size=1, opener=resumed).fetch()
            self.assertEqual(snapshot["unique_file_count"], 2)
            self.assertEqual(calls, [0, 1, 1])
            self.assertFalse(Path(str(output) + ".checkpoint").exists())

    def test_rejects_duplicate_page_records_and_non_tcga_participants(self):
        def opener(url, timeout):
            start = int(parse_qs(urlparse(url).query)["from"][0])
            return Response({"data": {"pagination": {"total": 2}, "hits": [
                {"id": "same", "access": "open", "cases": []}]}})
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(RuntimeError): GdcInventoryClient(Path(d)/"snap.json", page_size=1, opener=opener).fetch()
        counts = reconcile_file_records([{"cases": [{"case_id": "a", "submitter_id": "NOT-A-TCGA-ID"}]}])
        self.assertEqual(counts, {"unique_cases": 1, "unique_participants": 0})


if __name__ == "__main__": unittest.main()
