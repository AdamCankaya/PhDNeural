"""A1/A2 only. Run in the private data area. Never print individual records."""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

BASIL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASIL / "src"))

from data.adapters.brca.assay import download, gene_axis, link, primary, read_file  # noqa: E402
from data.adapters.brca.endpoint import SPEC  # noqa: E402
from data.adapters.brca.feasibility import candidates, flow, index_diagnosis, precision  # noqa: E402
from data.adapters.brca.provenance import POLICY, _compare_replay, lineage, verify_source  # noqa: E402
from data.adapters.brca.snapshot import (  # noqa: E402
    archive, dictionaries, encode, metadata, now, project_totals, sha,
)

PRIVATE = BASIL / "data" / "tcga" / "BRCA"
AXIS = "b59e4fa49bce8b8dd16d8a3003ab26aa62981a7981a5e810d0334acb5e2bdb93"
PUBLIC = {"open_files", "cases", "star_files", "primary_files", "primary_people",
          "diagnoses", "primary_samples", "gene_count", "eligible", "pN0", "pN1-3"}


def snapshot_dir(name):
    if not re.fullmatch(r"[a-z0-9][a-z0-9_-]{1,60}", name):
        raise ValueError("Invalid snapshot name")
    root = PRIVATE / "research" / name
    if root.resolve() != root:
        raise ValueError("Expected the private project data directory")
    return root


def summary(counts):
    """Only for reviewed top-level counts. Suppress the whole label block together."""
    if set(counts) - PUBLIC or any(type(n) is not int or n < 0 for n in counts.values()):
        raise ValueError("Unsafe report fields")
    labels = {"eligible", "pN0", "pN1-3"}
    hide = labels if any(counts.get(k, 0) < 10 for k in labels) else set()
    return {k: n for k, n in counts.items() if k not in hide and n >= 10}


def inventory(cases, files, linked, project):
    diagnoses = [d for c in cases for d in c.get("diagnoses", [])]
    if len({d["diagnosis_id"] for d in diagnoses}) != len(diagnoses):
        raise ValueError("Repeated diagnosis identifier")
    index = [d for c in cases if (d := index_diagnosis(c))]
    primary_rows = [row for row in linked if primary(row[1])]
    people = Counter(c["case_id"] for c, *_ in primary_rows)
    return dict(
        open_files=project["pagination"]["total"], cases=len(cases), star_files=len(files),
        primary_files=len(primary_rows), primary_bytes=sum(f["file_size"] for *_, f in primary_rows),
        primary_people=len(people), primary_samples=len({s["sample_id"] for _, s, _, _ in primary_rows}),
        primary_aliquots=len({a["aliquot_id"] for _, _, a, _ in primary_rows}),
        all_primary_samples=sum(primary(s) for c in cases for s in c["samples"]),
        repeated_people=sum(n > 1 for n in people.values()), diagnoses=len(diagnoses),
        with_diagnoses=sum(bool(c.get("diagnoses")) for c in cases),
        with_star_and_diagnoses=sum(bool(c.get("diagnoses")) and c["case_id"] in people for c in cases),
        with_star_and_index=sum(c["case_id"] in people and index_diagnosis(c) is not None for c in cases),
        multiple_diagnoses=sum(len(c.get("diagnoses", [])) > 1 for c in cases),
        primary_diagnoses=len(index), ages=sum(d.get("age_at_diagnosis") is not None for d in index),
        clinical_support=Counter(name for d in index for name, _ in candidates(d)),
        editions=Counter(d.get("ajcc_staging_system_edition") or "unknown" for d in index),
        workflows=Counter(f["analysis"]["workflow_version"] for f in files),
        clinical_categories=project["aggregations"]["data_category"]["buckets"],
    )


def bind_receipts(cohort, receipts, rows):
    """Bind every selected specimen to its validated bytes in the private decisions."""
    by_file = {r["file_id"]: r for r in receipts}
    if len(by_file) != len(receipts) or set(by_file) != {f["file_id"] for f in rows}:
        raise ValueError("Download and cohort inventory disagree")
    for record in cohort["decisions"]:
        if "file_id" in record:
            receipt = by_file[record["file_id"]]
            if receipt["status"] != "verified":
                raise ValueError("Unverified specimen")
            record["receipt_sha256"] = sha(encode(receipt))
            record["assay_sha256"] = receipt["sha256"]
        elif record["decision"] == "eligible":
            raise ValueError("Eligible participant without an assay")


def audit(root, mode):
    if (root.parent != PRIVATE / "research" or snapshot_dir(root.name) != root
            or mode not in {"inventory", "acquire", "replay"}):
        raise ValueError("Invalid private audit boundary")
    if root.exists() and any(p.resolve() != p for p in root.rglob("*")):
        raise ValueError("Linked paths in source archive")
    offline = mode == "replay"
    cases, files = metadata(root, offline)
    dictionary_receipts = dictionaries(root, offline)
    project, receipt = project_totals(root, offline)
    release = json.loads((root / "metadata.json").read_bytes())["release"]
    verify_source(cases, files, release, dictionary_receipts, project)
    linked = link(cases, files)
    totals = inventory(cases, files, linked, project)
    rows = [f for _, sample, _, f in linked if primary(sample)]
    display = {k: v for k, v in totals.items() if k in PUBLIC}
    if mode == "inventory":
        return summary(display)

    receipts = download(root, rows, offline)
    axis = None
    for row in rows:
        raw = read_file(root / "star" / (row["file_id"] + ".tsv"), row)
        axis = gene_axis(raw, axis)
    if not axis or sha(b"\n".join(axis)) != AXIS or POLICY["source_checksums"]["gene_axis"] != AXIS:
        raise ValueError("Unreviewed gene axis")
    cohort = flow(cases, linked)
    bind_receipts(cohort, receipts, rows)
    labels = SPEC["class_labels"]
    support = [cohort["classes"]["nodal7"][k] for k in labels]
    report = dict(
        schema="brca-a1-a2/1", metadata_sha256=sha((root / "metadata.json").read_bytes()),
        project_receipt=receipt, dictionaries=dictionary_receipts, inventory=totals,
        endpoint=SPEC, downloads=receipts, lineage=lineage(cases, files, cohort),
        gene_count=len(axis), gene_axis_sha256=AXIS, cohort=cohort, precision=precision(support),
        software={p.name: sha(p.read_bytes().replace(b"\r\n", b"\n")) for p in [
            Path(__file__), *(BASIL / "src/data/adapters/brca" / name for name in
                              ("snapshot.py", "assay.py", "endpoint.py", "feasibility.py", "provenance.py"))
        ]},
    )
    path = root / "audit.json"
    if offline or path.exists():
        recorded = json.loads(path.read_bytes())
        _compare_replay(recorded["evidence"], report)
    else:
        archive(path, encode({"validated_utc": now(), "evidence": report}))
    display.update(gene_count=len(axis), eligible=sum(support), **dict(zip(labels, support)))
    return summary(display)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("inventory", "acquire", "replay"))
    parser.add_argument("--snapshot", required=True)
    args = parser.parse_args()
    try:
        result = audit(snapshot_dir(args.snapshot), args.mode)
    except (KeyError, TypeError, ValueError, OSError, RuntimeError) as exc:
        raise SystemExit(f"Audit stopped ({type(exc).__name__}). Check private evidence.") from None
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
