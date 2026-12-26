"""A1 specimen relationships and resumable, checksum-verified STAR retrieval."""
from __future__ import annotations

import hashlib
import json
import math
import os
import re
import stat
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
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


def _identity(info):
    if (not stat.S_ISREG(info.st_mode) or info.st_nlink != 1
            or getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT):
        raise ValueError("Linked or special acquisition evidence")
    return info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns


def _stable_bytes(path, limit, identity):
    # Use no-follow where available. Verify the opened handle before reading on
    # every platform, including Windows, then check the handle and path again.
    def opener(name, flags):
        return os.open(name, flags | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0))

    if identity[2] > limit:
        raise ValueError("Oversized cached file")
    with open(path, "rb", opener=opener) as stream:
        if _identity(os.fstat(stream.fileno())) != identity:
            raise ValueError("Acquisition evidence changed before read")
        raw = stream.read(limit + 1)
        if (len(raw) != identity[2] or _identity(os.fstat(stream.fileno())) != identity
                or _identity(path.lstat()) != identity):
            raise ValueError("Acquisition evidence changed during read")
    return raw


def read_file(path, row):
    raw = _stable_bytes(path, row["file_size"], _identity(path.lstat()))
    verify(row, raw)
    return raw


def _checked_receipt(raw: bytes, expected: dict) -> dict:
    """Check the complete canonical record against listing evidence before TSV use."""
    receipt = json.loads(raw)
    if not isinstance(receipt, dict):
        raise ValueError("File receipt mismatch")
    when = receipt.get("retrieved_utc")
    digest = receipt.get("sha256")
    if (not isinstance(when, str) or not isinstance(digest, str)
            or not re.fullmatch("[0-9a-f]{64}", digest)
            or raw != encode(dict(expected, retrieved_utc=when, sha256=digest))):
        raise ValueError("File receipt mismatch")
    timestamp = datetime.fromisoformat(when)
    if timestamp.tzinfo != timezone.utc or when != timestamp.isoformat():
        raise ValueError("Invalid file receipt timestamp")
    return receipt


def acquire(root: Path, row, offline=False, get=retrieve):
    check_file(row)
    key = uuid(row["file_id"])
    url = API + "data/" + key
    path = root / "star" / (key + ".tsv")
    stamp = path.with_suffix(".receipt")
    # Source identity comes from the GDC adapter and checked listing, never the cache.
    expected = dict(file_id=key, file_name=row["file_name"], version=row.get("version"),
                    data_release=row.get("data_release"), workflow=row["analysis"], url=url,
                    md5=row["md5sum"], size=row["file_size"], status="verified", origin="GDC")
    if stamp.is_symlink() or path.is_symlink():
        raise ValueError("Linked acquisition evidence")
    if stamp.exists():
        stamp_id = _identity(stamp.lstat())
        encoded = _stable_bytes(stamp, 1_048_576, stamp_id)
        receipt = _checked_receipt(encoded, expected)
        if not path.is_file():
            raise ValueError("Missing archived TSV")
        file_id = _identity(path.lstat())
        data = read_file(path, row)
        if (receipt["sha256"] != sha(data) or _identity(path.lstat()) != file_id
                or _stable_bytes(stamp, 1_048_576, stamp_id) != encoded):
            raise ValueError("File receipt mismatch")
        return receipt

    # An orphan TSV has no verified origin. Never mint a receipt from cached bytes.
    if offline or path.exists():
        raise ValueError("Missing file receipt")
    data = get(url, row["file_size"])
    verify(row, data)
    receipt = dict(expected, retrieved_utc=now(), sha256=sha(data))
    encoded = encode(receipt)
    archive(path, data)
    archive(stamp, encoded)
    if _stable_bytes(stamp, 1_048_576, _identity(stamp.lstat())) != encoded:
        raise ValueError("File receipt mismatch")
    return receipt


def download(root, rows, offline=False):
    def one(row):
        try:
            return acquire(root, row, offline)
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
