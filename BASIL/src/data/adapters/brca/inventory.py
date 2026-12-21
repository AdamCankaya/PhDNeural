"""Paginated, open-only metadata inventory for GDC TCGA-BRCA files."""
from __future__ import annotations

import hashlib
import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

API = "https://api.gdc.cancer.gov/files"
FIELDS = ["file_id", "file_name", "md5sum", "file_size", "access", "data_type",
          "data_category", "data_format", "analysis.workflow_type", "cases.case_id",
          "cases.submitter_id", "cases.samples.sample_id", "cases.samples.submitter_id",
          "cases.samples.sample_type", "cases.samples.tissue_type", "cases.samples.tumor_descriptor"]


class GdcInventoryClient:
    """Download a resumable metadata snapshot; raw assay data is never fetched."""

    def __init__(self, output: Path, page_size: int = 500, opener=urllib.request.urlopen):
        self.output = Path(output)
        self.page_size = page_size
        self.opener = opener

    @property
    def checkpoint(self) -> Path:
        return self.output.with_suffix(self.output.suffix + ".checkpoint")

    def _load_checkpoint(self) -> tuple[int, int | None, dict[str, dict[str, Any]]]:
        if not self.checkpoint.is_file():
            return 0, None, {}
        state = json.loads(self.checkpoint.read_text(encoding="utf-8"))
        return int(state["next_offset"]), state.get("reported_total"), state["records"]

    def _save_checkpoint(self, start: int, total: int, records: dict[str, dict[str, Any]]) -> None:
        payload = {"next_offset": start, "reported_total": total, "records": records}
        self.checkpoint.write_text(json.dumps(payload, sort_keys=True), encoding="utf-8")

    def fetch(self) -> dict[str, Any]:
        self.output.parent.mkdir(parents=True, exist_ok=True)
        start, total, records = self._load_checkpoint()
        while total is None or start < total:
            filters = {"op": "and", "content": [
                {"op": "in", "content": {"field": "cases.project.project_id", "value": ["TCGA-BRCA"]}},
                {"op": "=", "content": {"field": "access", "value": "open"}},
            ]}
            params = urllib.parse.urlencode({"filters": json.dumps(filters), "fields": ",".join(FIELDS),
                "format": "JSON", "size": self.page_size, "from": start})
            with self.opener(f"{API}?{params}", timeout=60) as response:
                payload = json.load(response)
            hits = payload["data"]["hits"]
            response_total = int(payload["data"]["pagination"]["total"])
            if total is not None and total != response_total:
                raise RuntimeError("GDC pagination total changed during inventory retrieval")
            total = response_total
            for item in hits:
                if item.get("access") != "open":
                    raise ValueError("GDC returned a non-open file in an open-only query")
                records[item["id"]] = item
            if not hits and start < total:
                raise RuntimeError("GDC pagination ended before reported total")
            start += len(hits)
            if start > total:
                raise RuntimeError("GDC returned more records than its pagination total")
            self._save_checkpoint(start, total, records)
        if total is None or start != total or len(records) != total:
            raise RuntimeError("GDC pagination did not reconcile to a complete unique file inventory")
        ordered = [records[key] for key in sorted(records)]
        snapshot = {"source": API, "project": "TCGA-BRCA", "access": "open", "retrieved_unix": int(time.time()),
                    "query_fields": FIELDS, "reported_total": total, "unique_file_count": len(ordered),
                    "records": ordered}
        encoded = (json.dumps(snapshot, indent=2, sort_keys=True) + "\n").encode()
        tmp = self.output.with_suffix(self.output.suffix + ".partial")
        tmp.write_bytes(encoded)
        tmp.replace(self.output)
        self.checkpoint.unlink(missing_ok=True)
        return snapshot


def reconcile_file_records(records: list[dict[str, Any]]) -> dict[str, int]:
    """Count unique GDC cases and TCGA participant barcodes across nested records."""
    case_ids: set[str] = set()
    participants: set[str] = set()
    for record in records:
        for case in record.get("cases", []):
            if case.get("case_id"):
                case_ids.add(case["case_id"])
            sid = case.get("submitter_id", "")
            if re.fullmatch(r"TCGA-[A-Z0-9]{2}-[A-Z0-9]{4}(?:-.+)?", sid):
                participants.add(sid[:12])
    return {"unique_cases": len(case_ids), "unique_participants": len(participants)}


def verify_local_files(snapshot: dict[str, Any], directory: Path) -> dict[str, int]:
    """Report missing or checksum-mismatched downloaded files without exposing IDs."""
    failures = {"missing": 0, "checksum_mismatch": 0}
    for item in snapshot["records"]:
        path = Path(directory) / item["id"] / item["file_name"]
        if not path.is_file():
            failures["missing"] += 1
            continue
        if item.get("md5sum"):
            digest = hashlib.md5(path.read_bytes()).hexdigest()  # GDC integrity checksum
            if digest.lower() != item["md5sum"].lower():
                failures["checksum_mismatch"] += 1
    return failures
