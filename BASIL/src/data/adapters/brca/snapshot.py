"""A1. Preserve the original GDC responses in an append-only research snapshot."""
from __future__ import annotations

import hashlib
import json
import os
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import URLError
from urllib.parse import urlencode
from urllib.request import urlopen
from uuid import uuid4

API = "https://api.gdc.cancer.gov/"
PROJECT = "TCGA-BRCA"
WORKFLOW = "STAR - Counts"
KIND = "Gene Expression Quantification"
CASE_FIELDS = (
    "case_id,submitter_id,project.project_id,index_date,tissue_source_site.code,"
    "diagnoses.diagnosis_id,diagnoses.diagnosis_is_primary_disease,"
    "diagnoses.classification_of_tumor,diagnoses.primary_diagnosis,diagnoses.morphology,"
    "diagnoses.tissue_or_organ_of_origin,diagnoses.age_at_diagnosis,diagnoses.days_to_diagnosis,"
    "diagnoses.ajcc_pathologic_stage,diagnoses.ajcc_staging_system_edition,"
    "diagnoses.ajcc_pathologic_t,diagnoses.ajcc_pathologic_n,diagnoses.ajcc_pathologic_m,"
    "diagnoses.prior_treatment,diagnoses.treatments.days_to_treatment_start,"
    "diagnoses.days_to_last_follow_up,demographic.vital_status,demographic.days_to_death,"
    "samples.sample_id,samples.submitter_id,samples.sample_type,samples.tissue_type,"
    "samples.tumor_descriptor,samples.days_to_collection,samples.days_to_sample_procurement,"
    "samples.preservation_method,samples.portions.analytes.aliquots.aliquot_id,"
    "samples.portions.analytes.aliquots.submitter_id"
)
FILE_FIELDS = (
    "file_id,file_name,file_size,md5sum,access,state,data_format,data_type,experimental_strategy,"
    "analysis.workflow_type,analysis.workflow_version,cases.case_id,cases.submitter_id,"
    "cases.project.project_id,associated_entities.case_id,associated_entities.entity_type,"
    "associated_entities.entity_id,associated_entities.entity_submitter_id,version,data_release"
)


def now():
    return datetime.now(timezone.utc).isoformat()


def encode(obj):
    return (json.dumps(obj, sort_keys=True, allow_nan=False) + "\n").encode()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def archive(path: Path, data: bytes):
    """Atomic create, never replace a previous acquisition."""
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(f".{uuid4()}.partial")
    with temp.open("xb") as out:
        out.write(data)
    try:
        if os.name == "nt":
            # Windows rename is atomic and refuses an existing destination.
            temp.rename(path)
        else:
            path.hardlink_to(temp)
    finally:
        temp.unlink(missing_ok=True)


def retrieve(url, limit, opener=urlopen):
    if type(limit) is not int or not 0 < limit <= 64_000_000:
        raise ValueError("Invalid response size limit")
    for attempt in range(4):
        try:
            with opener(url, timeout=90) as stream:
                data = stream.read(limit + 1)
            if len(data) > limit:
                raise ValueError("GDC response larger than expected")
            return data
        except (URLError, TimeoutError, ConnectionError) as exc:
            if attempt == 3 or getattr(exc, "code", 0) in (400, 401, 403, 404):
                raise RuntimeError(f"GDC retrieval failed ({getattr(exc, 'code', 'network')})") from None
            time.sleep(2 ** attempt)


def query(endpoint, offset, size):
    filters = {"project.project_id": PROJECT} if endpoint == "cases" else {
        "cases.project.project_id": PROJECT, "access": "open",
        "analysis.workflow_type": WORKFLOW, "data_type": KIND,
    }
    return {
        "filters": json.dumps({"op": "and", "content": [
            {"op": "in", "content": {"field": k, "value": [v]}} for k, v in filters.items()
        ]}),
        "fields": CASE_FIELDS if endpoint == "cases" else FILE_FIELDS,
        "sort": "case_id:asc" if endpoint == "cases" else "file_id:asc",
        "from": offset, "size": size, "format": "JSON",
    }


def check_file(row):
    if (row.get("access"), row.get("data_type"), row.get("analysis", {}).get("workflow_type"),
        row.get("experimental_strategy"), row.get("data_format"), row.get("state")) != (
            "open", KIND, WORKFLOW, "RNA-Seq", "TSV", "released"):
        raise ValueError("Unexpected access, assay, format or release status")
    if not row.get("cases") or any(c["project"]["project_id"] != PROJECT for c in row["cases"]):
        raise ValueError("Unexpected project")
    if (not row["analysis"].get("workflow_version") or not row.get("file_name")
            or type(row.get("file_size")) is not int or not 0 < row["file_size"] <= 16_000_000
            or not isinstance(row.get("md5sum"), str) or len(row["md5sum"]) != 32):
        raise ValueError("Incomplete file metadata")


def page(root, name, url, offline):
    path = root / (name + ".json")
    stamp = root / (name + ".receipt")
    if not stamp.exists():
        if offline or path.exists():
            raise ValueError("Missing or unfinished response receipt")
        raw = retrieve(url, 64_000_000)
        json.loads(raw)
        archive(path, raw)
        archive(stamp, encode(dict(url=url, retrieved=now(), sha256=sha(raw))))
    receipt = json.loads(stamp.read_bytes())
    raw = path.read_bytes()
    if receipt["url"] != url or sha(raw) != receipt["sha256"]:
        raise ValueError("Snapshot query or checksum mismatch")
    return json.loads(raw), receipt


def project_totals(root, offline):
    filters = {"op": "and", "content": [
        {"op": "in", "content": {"field": k, "value": [v]}}
        for k, v in [("cases.project.project_id", PROJECT), ("access", "open")]
    ]}
    url = API + "files?" + urlencode(dict(filters=json.dumps(filters), size=0,
                                         facets="data_category,data_type,access"))
    result, receipt = page(root, "open-summary", url, offline)
    data = result["data"]
    total = data["pagination"]["total"]
    buckets = data["aggregations"]
    # GDC facets include alternatives for their own filter. No file rows requested here.
    access = {b["key"]: b["doc_count"] for b in buckets["access"]["buckets"]}
    if (result.get("warnings") or data["hits"] or access.get("open") != total
            or sum(b["doc_count"] for b in buckets["data_category"]["buckets"]) != total):
        raise ValueError("Open file totals do not reconcile")
    return data, receipt


def dictionaries(root, offline):
    expected = {
        "case": ("index_date", "submitter_id"),
        "diagnosis": ("ajcc_pathologic_stage", "ajcc_pathologic_t", "ajcc_pathologic_n",
                      "ajcc_staging_system_edition", "prior_treatment", "days_to_diagnosis"),
        "sample": ("sample_type", "tissue_type", "tumor_descriptor", "days_to_collection",
                   "days_to_sample_procurement", "preservation_method"),
    }
    receipts = {}
    for name, fields in expected.items():
        url = API + "v0/submission/_dictionary/" + name
        doc, receipts[name] = page(root, "dictionary-" + name, url, offline)
        if not set(fields).issubset(doc["properties"]):
            raise ValueError("GDC dictionary drift")
    return receipts


def metadata(root, offline=False, size=250):
    manifest_path = root / "metadata.json"
    replay = offline or manifest_path.exists()
    status, receipt = page(root, "release", API + "status", replay)
    release = status["data_release"]
    if not replay and json.loads(retrieve(API + "status", 10000))["data_release"] != release:
        raise ValueError("GDC release changed during restart")
    manifest = dict(schema="brca-a1/2", release=release, responses=[receipt], counts={})
    results = {}
    for ep in ("cases", "files"):
        rows, seen, total = [], set(), None
        key = "case_id" if ep == "cases" else "file_id"
        while total is None or len(rows) < total:
            url = API + ep + "?" + urlencode(query(ep, len(rows), size))
            payload, receipt = page(root, f"{ep}-{len(rows)}", url, replay)
            manifest["responses"].append(receipt)
            warnings = payload.get("warnings")
            # The API returns these two useful attributes despite this advisory.
            if warnings and not (ep == "files" and list(warnings) == ["fields"]
                                 and warnings["fields"] in (
                                     "unrecognized values: [version, data_release]",
                                     "unrecognized values: [data_release, version]")):
                raise ValueError(f"Unexpected GDC fields warning {warnings}")
            data = payload["data"]
            hits, meta = data["hits"], data["pagination"]
            if total is None:
                total = meta["total"]
            if (not hits or total != meta["total"] or meta["from"] != len(rows)
                    or len(hits) != meta["count"] or len(rows) + len(hits) > total):
                raise ValueError("GDC page does not reconcile")
            for row in hits:
                if not row[key] or row[key] != row["id"] or row[key] in seen:
                    raise ValueError("Repeated or mismatched GDC record")
                if ep == "files":
                    check_file(row)
                elif row["project"]["project_id"] != PROJECT:
                    raise ValueError("Unexpected case project")
                seen.add(row[key])
                rows.append(row)
        manifest["counts"][ep] = len(rows)
        results[ep] = rows
    if replay:
        if json.loads(manifest_path.read_bytes()) != manifest:
            raise ValueError("Snapshot manifest mismatch")
    else:
        if json.loads(retrieve(API + "status", 10000))["data_release"] != release:
            raise ValueError("GDC release changed during retrieval")
        archive(manifest_path, encode(manifest))
    return results["cases"], results["files"]
