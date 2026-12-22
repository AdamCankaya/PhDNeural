"""General open GDC file inventory. Use snapshot.py for the release-pinned A1 audit."""
from __future__ import annotations

import hashlib
import json
import os
import re
import stat
import time
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any
from uuid import uuid4

from .snapshot import archive, encode, sha

API = "https://api.gdc.cancer.gov/files"
FIELDS = ["file_id", "file_name", "md5sum", "file_size", "access", "data_type",
          "data_category", "data_format", "analysis.workflow_type", "cases.case_id",
          "cases.submitter_id", "cases.samples.sample_id", "cases.samples.submitter_id",
          "cases.samples.sample_type", "cases.samples.tissue_type", "cases.samples.tumor_descriptor"]


def _safe_component(value: object) -> bool:
    return (isinstance(value, str) and bool(value) and value not in {".", ".."}
            and not value.endswith((" ", ".")) and not re.search(r'[\\/:*?"<>|\x00-\x1f]', value)
            and not re.fullmatch(r"(?i)(?:con|prn|aux|nul|com[1-9]|lpt[1-9])(?:\..*)?", value))


def _check_file(item: dict[str, Any]) -> None:
    if not _safe_component(item.get("file_name")):
        raise ValueError("Invalid inventory file name")
    if (not isinstance(item.get("md5sum"), str)
            or re.fullmatch(r"[0-9a-fA-F]{32}", item["md5sum"]) is None):
        raise ValueError("Invalid inventory checksum")
    if type(item.get("file_size")) is not int or item["file_size"] < 0:
        raise ValueError("Invalid inventory file size")


def _check_record(item: dict[str, Any]) -> None:
    if (not isinstance(item, dict) or not _safe_component(item.get("id"))
            or item.get("access") != "open" or item.get("file_id", item["id"]) != item["id"]):
        raise ValueError("Invalid or non-open GDC file")
    _check_file(item)
    cases = item.get("cases")
    if not isinstance(cases, list):
        raise ValueError("Invalid GDC relationships")
    for case in cases:
        if (not isinstance(case, dict) or not _safe_component(case.get("case_id"))
                or not isinstance(case.get("samples", []), list)
                or any(not isinstance(sample, dict) or not _safe_component(sample.get("sample_id"))
                       for sample in case.get("samples", []))):
            raise ValueError("Incomplete GDC relationships")


def _entry(path: Path) -> os.stat_result:
    info = path.lstat()
    if (stat.S_ISLNK(info.st_mode)
            or getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
            or not (stat.S_ISDIR(info.st_mode) or stat.S_ISREG(info.st_mode) and info.st_nlink == 1)):
        raise ValueError("Linked or special inventory entry")
    return info


def recovery_digest(root: Path) -> str:
    """Fingerprint a quiescent read-only snapshot. Compare to a separately held pin.

    This checks copy fidelity only. Authenticity, source replay, metadata permissions
    and authorization are independent controls. Never log the private file inventory.
    """
    root = Path(root).absolute()
    if root.resolve(strict=True) != root or not stat.S_ISDIR(_entry(root).st_mode):
        raise ValueError("Invalid recovery root")
    entries = {}
    pending = [root]
    while pending:
        directory = pending.pop()
        # scandir propagates enumeration failures instead of silently skipping subtrees.
        with os.scandir(directory) as children:
            for child in children:
                if not _safe_component(child.name):
                    raise ValueError("Unsafe recovery entry name")
                path = directory / child.name
                info = _entry(path)
                name = path.relative_to(root).as_posix()
                if stat.S_ISDIR(info.st_mode):
                    entries[name] = None
                    pending.append(path)
                    continue
                with path.open("rb") as stream:
                    digest = hashlib.file_digest(stream, "sha256").hexdigest()
                after = _entry(path)
                if (not os.path.samestat(info, after) or info.st_size != after.st_size
                        or info.st_mtime_ns != after.st_mtime_ns):
                    raise ValueError("Inventory changed during recovery check")
                entries[name] = [info.st_size, digest]
    if not all(entries.get(name) for name in ("audit.json", "metadata.json")):
        raise ValueError("Missing recovery evidence")
    return sha(encode({"schema": "brca-recovery/1", "entries": entries}))


def verify_recovery_copy(root: Path, expected: str) -> None:
    """Require the custodian's original pin before replay. Never infer a missing pin."""
    if not isinstance(expected, str) or not re.fullmatch("[0-9a-f]{64}", expected):
        raise ValueError("Missing or malformed recovery pin")
    if recovery_digest(root) != expected:
        raise ValueError("Recovery inventory mismatch")


class GdcInventoryClient:
    """Download a resumable metadata snapshot; raw assay data is never fetched."""

    def __init__(self, output: Path, page_size: int = 500, opener=urllib.request.urlopen):
        if type(page_size) is not int or page_size <= 0:
            raise ValueError("Invalid page size")
        self.output = Path(output)
        self.page_size = page_size
        self.opener = opener

    @property
    def checkpoint(self) -> Path:
        return self.output.with_suffix(self.output.suffix + ".checkpoint")

    def _load_checkpoint(self) -> tuple[int, int | None, dict[str, dict[str, Any]]]:
        if not self.checkpoint.is_file():
            return 0, None, {}
        try:
            state = json.loads(self.checkpoint.read_text(encoding="utf-8"))
            if not isinstance(state, dict):
                raise ValueError("checkpoint root must be an object")
            digest = state.pop("sha256", None)
            rows = state["records"]
            start, total = state["next_offset"], state["reported_total"]
        except (OSError, ValueError, KeyError, TypeError) as exc:
            raise ValueError("Invalid inventory checkpoint") from exc
        if (digest != sha(encode(state)) or state.get("fields") != FIELDS
                or not isinstance(rows, dict) or type(start) is not int or start != len(rows)
                or type(total) is not int or not start <= total
                or any(not isinstance(row, dict) or row.get("access") != "open"
                       or row.get("id") != key for key, row in rows.items())):
            raise ValueError("Invalid inventory checkpoint")
        for row in rows.values():
            _check_record(row)
        return start, total, rows

    def _save_checkpoint(self, start: int, total: int, records: dict[str, dict[str, Any]]) -> None:
        payload = {"next_offset": start, "reported_total": total, "records": records, "fields": FIELDS}
        payload["sha256"] = sha(encode(payload))
        # A crash before replace must not block the next retry or destroy the old copy.
        partial = self.checkpoint.with_suffix(f".checkpoint.{uuid4()}.next")
        archive(partial, encode(payload))
        partial.replace(self.checkpoint)

    def fetch(self) -> dict[str, Any]:
        if self.output.exists():
            raise FileExistsError("Use a new snapshot path")
        self.output.parent.mkdir(parents=True, exist_ok=True)
        start, total, records = self._load_checkpoint()
        while total is None or start < total:
            filters = {"op": "and", "content": [
                {"op": "in", "content": {"field": "cases.project.project_id", "value": ["TCGA-BRCA"]}},
                {"op": "=", "content": {"field": "access", "value": "open"}},
            ]}
            params = urllib.parse.urlencode({"filters": json.dumps(filters), "fields": ",".join(FIELDS),
                "format": "JSON", "sort": "file_id:asc", "size": self.page_size, "from": start})
            with self.opener(f"{API}?{params}", timeout=60) as response:
                payload = json.load(response)
            try:
                data = payload["data"]
                hits = data["hits"]
                pagination = data["pagination"]
                response_total = pagination["total"]
                response_from = pagination["from"]
                response_count = pagination["count"]
            except (KeyError, TypeError) as exc:
                raise ValueError("Incomplete GDC inventory page") from exc
            if (not isinstance(hits, list) or type(response_total) is not int
                    or type(response_from) is not int or type(response_count) is not int
                    or response_from != start or response_count != len(hits)
                    or response_count > self.page_size or response_total < 0):
                raise ValueError("Invalid GDC inventory pagination")
            if total is not None and total != response_total:
                raise RuntimeError("GDC pagination total changed during inventory retrieval")
            total = response_total
            for item in hits:
                _check_record(item)
                if item["id"] in records:
                    raise RuntimeError("Repeated file across GDC pages")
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
        reconcile_file_records(ordered)
        snapshot = {"source": API, "project": "TCGA-BRCA", "access": "open", "retrieved_unix": int(time.time()),
                    "query_fields": FIELDS, "reported_total": total, "unique_file_count": len(ordered),
                    "records": ordered}
        encoded = (json.dumps(snapshot, indent=2, sort_keys=True) + "\n").encode()
        archive(self.output, encoded)
        self.checkpoint.unlink(missing_ok=True)
        return snapshot


def reconcile_file_records(records: list[dict[str, Any]]) -> dict[str, int]:
    """Count unique GDC cases and TCGA participant barcodes across nested records."""
    if not isinstance(records, list):
        raise ValueError("Invalid inventory records")
    case_ids: set[str] = set()
    participants: set[str] = set()
    by_case: dict[str, str] = {}
    by_participant: dict[str, str] = {}
    for record in records:
        if not isinstance(record, dict) or not isinstance(record.get("cases"), list):
            raise ValueError("Invalid file-to-case relationship")
        for case in record.get("cases", []):
            if not isinstance(case, dict) or not _safe_component(case.get("case_id")):
                raise ValueError("Invalid case relationship")
            case_id = case["case_id"]
            case_ids.add(case_id)
            sid = case.get("submitter_id", "")
            if isinstance(sid, str) and re.fullmatch(r"TCGA-[A-Z0-9]{2}-[A-Z0-9]{4}", sid):
                if (by_case.setdefault(case_id, sid) != sid
                        or by_participant.setdefault(sid, case_id) != case_id):
                    raise ValueError("Conflicting case and participant identities")
                participants.add(sid)
    return {"unique_cases": len(case_ids), "unique_participants": len(participants)}


def verify_local_files(snapshot: dict[str, Any], directory: Path) -> dict[str, int]:
    """Report missing files and combined size/checksum failures without exposing IDs."""
    if not isinstance(snapshot, dict) or not isinstance(snapshot.get("records"), list):
        raise ValueError("Invalid inventory snapshot")
    for field in ("reported_total", "unique_file_count"):
        if field in snapshot and (type(snapshot[field]) is not int
                                  or snapshot[field] != len(snapshot["records"])):
            raise ValueError("Inventory count mismatch")
    if snapshot.get("access", "open") != "open":
        raise ValueError("Non-open inventory")
    failures = {"missing": 0, "checksum_mismatch": 0}
    seen: set[str] = set()
    base = Path(directory).resolve()
    for item in snapshot["records"]:
        if not isinstance(item, dict) or not _safe_component(item.get("id")):
            raise ValueError("Invalid inventory file record")
        if item.get("access") != "open" or item.get("file_id", item["id"]) != item["id"]:
            raise ValueError("Inconsistent inventory file record")
        if item["id"] in seen:
            raise ValueError("Duplicate inventory file record")
        seen.add(item["id"])
        _check_file(item)
        path = Path(directory) / item["id"] / item["file_name"]
        if path.resolve() != base / item["id"] / item["file_name"]:
            raise ValueError("File outside inventory directory")
        try:
            _entry(path.parent)
            info = _entry(path)
        except FileNotFoundError:
            failures["missing"] += 1
            continue
        if not stat.S_ISREG(info.st_mode):
            raise ValueError("Invalid inventory file type")
        digest = hashlib.md5(usedforsecurity=False)
        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1048576), b""):
                digest.update(chunk)
        if info.st_size != item["file_size"] or digest.hexdigest() != item["md5sum"].lower():
            failures["checksum_mismatch"] += 1
    return failures
