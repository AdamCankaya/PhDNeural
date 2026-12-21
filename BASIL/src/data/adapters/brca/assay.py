"""A1 specimen relationships and resumable, checksum-verified STAR retrieval."""
from __future__ import annotations

import hashlib
import json
import math
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from uuid import UUID

from .snapshot import API, archive, check_file, encode, now, retrieve, sha

HEADER = (b"gene_id\tgene_name\tgene_type\tunstranded\tstranded_first\tstranded_second\t"
          b"tpm_unstranded\tfpkm_unstranded\tfpkm_uq_unstranded")
SUMMARY = (b"N_unmapped", b"N_multimapping", b"N_noFeature", b"N_ambiguous")
GENE = re.compile(rb"ENSG[0-9]{11}\.[0-9]+(?:_PAR_Y)?")


def gene_axis(data, reference=None):
    """Validate each actual TSV, preserving versioned IDs and excluding STAR counters."""
    lines = iter(data.splitlines())
    if next(lines, None) != b"# gene-model: GENCODE v36" or next(lines, None) != HEADER:
        raise ValueError("Unexpected annotation or STAR header")
    for key in SUMMARY:
        if next(lines, b"").split(b"\t", 1)[0] != key:
            raise ValueError("Missing STAR counter")
    genes = []
    total = 0.0
    for line in lines:
        fields = line.split(b"\t")
        if len(fields) != 9:
            raise ValueError("Unexpected STAR column count")
        gene = fields[0]
        if reference is None:
            if not GENE.fullmatch(gene):
                raise ValueError("Invalid versioned gene ID")
        elif len(genes) >= len(reference) or reference[len(genes)] != gene:
            raise ValueError("Unexpected gene or order")
        try:
            tpm = float(fields[6])
        except ValueError:
            raise ValueError("Non-numeric TPM") from None
        if not math.isfinite(tpm) or tpm < 0:
            raise ValueError("Invalid TPM")
        total += tpm
        genes.append(gene)
    if not genes or len(set(genes)) != len(genes) or not math.isclose(total, 1e6, rel_tol=0.001):
        raise ValueError("Missing or duplicated genes or invalid TPM total")
    if reference is not None and len(genes) != len(reference):
        raise ValueError("Truncated gene axis")
    return genes


def uuid(value):
    if not isinstance(value, str) or str(UUID(value)) != value:
        raise ValueError("Invalid UUID")
    return value


def link(cases, files):
    """One GDC associated aliquot per file. Never join by barcode truncation."""
    people, aliquots, samples, seen = set(), {}, set(), set()
    for case in cases:
        participant = case["submitter_id"]
        if (not re.fullmatch(r"TCGA-[A-Z0-9]{2}-[A-Z0-9]{4}", participant)
                or participant in people or uuid(case["case_id"]) in seen):
            raise ValueError("Invalid or duplicate participant")
        seen.add(case["case_id"])
        people.add(participant)
        for sample in case.get("samples", []):
            if uuid(sample["sample_id"]) in samples:
                raise ValueError("Duplicate specimen")
            samples.add(sample["sample_id"])
            for portion in sample.get("portions", []):
                for analyte in portion.get("analytes", []):
                    for aliquot in analyte.get("aliquots", []):
                        key = uuid(aliquot["aliquot_id"])
                        if key in aliquots:
                            raise ValueError("Ambiguous aliquot")
                        aliquots[key] = case, sample, aliquot

    linked, ids = [], set()
    for row in files:
        check_file(row)
        if uuid(row["file_id"]) in ids:
            raise ValueError("Duplicate file")
        ids.add(row["file_id"])
        entity, = row["associated_entities"]
        parent, = row["cases"]
        case, sample, aliquot = aliquots[entity["entity_id"]]
        if not (entity["entity_type"] == "aliquot"
                and entity["case_id"] == case["case_id"] == parent["case_id"]
                and parent["submitter_id"] == case["submitter_id"]
                and entity["entity_submitter_id"] == aliquot["submitter_id"]
                and aliquot["submitter_id"].startswith(sample["submitter_id"] + "-")
                and sample["submitter_id"].startswith(case["submitter_id"] + "-")):
            raise ValueError("Conflicting specimen identifiers")
        linked.append((case, sample, aliquot, row))
    return linked


def primary(sample):
    return (sample["sample_type"] == "Primary Tumor" and sample["tissue_type"] == "Tumor"
            and sample["tumor_descriptor"] == "Primary"
            and re.fullmatch(r"TCGA-[A-Z0-9]{2}-[A-Z0-9]{4}-01[A-Z]", sample["submitter_id"])
            is not None)


def verify(row, data):
    if len(data) != row["file_size"] or hashlib.md5(data, usedforsecurity=False).hexdigest() != row["md5sum"]:
        raise ValueError("Size or GDC checksum mismatch")


def read_file(path, row):
    if path.stat().st_size != row["file_size"]:
        raise ValueError("Unexpected cached file size")
    with path.open("rb") as stream:
        raw = stream.read(row["file_size"] + 1)
    verify(row, raw)
    return raw


def acquire(root: Path, row, offline=False, get=retrieve, cache=None):
    check_file(row)
    key = uuid(row["file_id"])
    url = API + "data/" + key
    path = root / "star" / (key + ".tsv")
    stamp = path.with_suffix(".receipt")
    if not path.exists():
        if offline or stamp.exists():
            raise ValueError("Missing archived TSV")
        data = read_file(cache, row) if cache else get(url, row["file_size"])
        verify(row, data)
        archive(path, data)
    else:
        data = read_file(path, row)
    evidence = dict(file_id=key, file_name=row["file_name"], version=row.get("version"),
                    data_release=row.get("data_release"), workflow=row["analysis"], url=url,
                    md5=row["md5sum"], sha256=sha(data), size=len(data), status="verified")
    if not stamp.exists():
        if offline:
            raise ValueError("Missing file receipt")
        archive(stamp, encode(dict(evidence, retrieved_utc=now(),
                                   origin="verified prior copy" if cache else "GDC")))
    receipt = json.loads(stamp.read_bytes())
    if not receipt.get("retrieved_utc") or any(receipt[k] != v for k, v in evidence.items()):
        raise ValueError("File receipt mismatch")
    return receipt


def download(root, rows, offline=False, cache_dir=None):
    cache = {p.name: p for p in cache_dir.rglob("*.tsv")} if cache_dir and not offline else {}

    def one(row):
        try:
            return acquire(root, row, offline, cache=cache.get(row["file_name"]))
        except (RuntimeError, OSError, ValueError) as error:
            return {"status": type(error).__name__, "file_id": row["file_id"]}

    with ThreadPoolExecutor(max_workers=3) as pool:
        receipts = list(pool.map(one, rows))
    failures = [r for r in receipts if r["status"] != "verified"]
    if failures:
        log = root / ("failures-" + sha(encode(failures)) + ".json")
        if not offline and not log.exists():
            archive(log, encode(failures))
        raise ValueError(f"{len(failures)} unverified downloads")
    return receipts
