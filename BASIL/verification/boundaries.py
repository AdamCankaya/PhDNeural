"""Independent H1/H2 attacks against B's memory-only P0 interface."""
import sys
from dataclasses import replace
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

sys.path.insert(0, str(Path("BASIL").resolve()))
from src.data.adapters.brca.development_fixtures import synthetic
from src.data.adapters.brca.research_loader import load_cohort
from src.data.adapters.brca.provisional import replay_a_cohort
from src.data.splitting import private_archive as archive
from src.data.splitting.brca import SplitPolicy, reserve_once
from src.data.splitting.private_archive import SyntheticArchive

failures = []


def reject(name, fn):
    try:
        fn()
    except (ValueError, PermissionError):
        return
    failures.append(name)
    print("ACCEPTED prohibited", name)


data, policy = synthetic()
with TemporaryDirectory() as temp:
    context = Path(temp).resolve()
    clean = load_cohort(data, policy, synthetic=True)
    store = SyntheticArchive()
    split = SplitPolicy("agent4-isolation-v1", 42, 4, 0.20, True, 1, 2, 1, 4)

    # An explicit provenance claim must not turn fabricated measurements into research.
    forged = dict(data, is_synthetic=False)
    for key in ("clinical", "assays"):
        forged[key] = [dict(row, is_synthetic=False) for row in data[key]]
    reject("uniform real designation without trusted source", lambda:
           load_cohort(forged, policy, synthetic=False))

    # Mixed provenance fails in each direction for both labels and measurements.
    for mode in (True, False):
        for table in ("clinical", "assays"):
            mixed = dict(data, is_synthetic=mode)
            mixed["clinical"] = [dict(r, is_synthetic=mode) for r in data["clinical"]]
            mixed["assays"] = [dict(r, is_synthetic=mode) for r in data["assays"]]
            mixed[table] = list(mixed[table])
            mixed[table][0] = dict(mixed[table][0], is_synthetic=not mode)
            reject(f"mixed {table} flags in mode {mode}", lambda m=mixed, s=mode:
                   load_cohort(m, policy, synthetic=s))
    # Substituting an individual value, label or source does not inherit verification.
    for table, field, value in (
        ("clinical", "labels", {**data["clinical"][0]["labels"], policy.endpoint_field: "1"}),
        ("assays", "features", dict(data["assays"][0]["features"], signal=0.125)),
        ("assays", "aliquot_id", "agent4-substituted-aliquot"),
    ):
        changed = dict(data, **{table: list(data[table])})
        changed[table][0] = dict(changed[table][0], **{field: value})
        reject(f"changed {table} {field} without recipe replay", lambda c=changed:
               load_cohort(c, policy, synthetic=True))

    # The splitter must reject all asserted authorization, with no file writes.
    for table, field, value in (
        ("clinical", "label_origin", "clinical"),
        ("assays", "measurement_origin", "real_patient"),
        ("clinical", "snapshot_id", "stale"),
        ("assays", "sha256", "0" * 64),
        ("clinical", "sha256", None),
    ):
        altered = deepcopy(data)
        evidence = altered[table][0]["origin"]
        if value is None:
            del evidence[field]
        else:
            evidence[field] = value
        reject("unverified " + table + " " + field, lambda:
               load_cohort(altered, policy, synthetic=True))

    forged_origin = replace(clean.schema.origin, data_origin="real_patient", is_synthetic=False)
    forged_cohort = replace(clean, schema=replace(clean.schema, origin=forged_origin))
    reject("caller selected research origin", lambda:
           reserve_once(forged_cohort, split, context))
    reject("invented approval string", lambda:
           reserve_once(forged_cohort, split, context, approval_id="fabricated-approval"))
    reject("approval on synthetic reservation", lambda:
           reserve_once(clean, split, store, approval_id="fabricated-approval"))

    # Real/synthetic path aliases and durable file APIs all fail closed.
    for directory in (context, context / "..", context / ".", context / "nested"):
        reject("arbitrary path cannot grant a reservation", lambda d=directory:
               reserve_once(clean, split, d))
    outside = context / "simulated-research"
    # Replay the old exact snapshot-directory and approval route independently of the loader.
    designated = replace(clean, schema=replace(clean.schema, is_synthetic=False))
    with patch.object(archive, "PRIVATE", outside):
        folder = outside / archive.digest(designated.schema.snapshot_id)
        reject("unapproved reservation under simulated research root", lambda:
               reserve_once(designated, split, folder))
        reject("invented approval under simulated research root", lambda:
               reserve_once(designated, split, folder, approval_id="fabricated-qa-only"))
        reject("synthetic reservation under simulated research root", lambda:
               reserve_once(clean, split, outside / "misplaced"))
    # Exercise the actual C temporary-directory exception with a valid A cohort.
    with patch.object(archive, "PRIVATE", context):
        fixture = replay_a_cohort()
        reject("C synthetic sandbox coinciding with protected root", lambda:
               reserve_once(fixture, split, context))
    for args in ((context, False, "cache.json"), (context, True, "../escape.json"),
                 (outside, True, "cache.json"), (outside, False, "cache.json")):
        reject("filesystem artifact API disabled", lambda a=args: archive.location(*a))

    # Positive in-memory development is allowed only in B's sealed synthetic store.
    development = reserve_once(clean, split, store)
    assert development.receipt and len(development.rows) < len(clean.rows)
    assert store._development is development
    assert not list(context.iterdir())
    assert not outside.exists()

if failures:
    print("P0 BLOCKED, prohibited cases accepted:", len(failures), failures)
    sys.exit(2)
print("PASS B 1.0 source replay, forged origins/grants, mixed rows, path aliases, "
      "disabled files, and an isolated synthetic memory reservation")
