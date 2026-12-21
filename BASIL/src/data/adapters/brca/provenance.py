"""P0 source evidence. A verified audit never grants research authorization."""
import json
from collections import Counter

from .endpoint import EXPERIMENT, SPEC, nodal_label, validate_example
from .feasibility import index_diagnosis
from .snapshot import encode, sha

POLICY = json.loads((EXPERIMENT / "provenance.json").read_bytes())
POLICY_SHA = "9118f550b8a0fff58fda26eb65e7ba94fa422c4cb942043d2af59ec69a839a47"


def policy_check():
    if (sha(encode(POLICY)) != POLICY_SHA
            or sha(encode(SPEC)) != POLICY["endpoint_sha256"]
            or POLICY["endpoint_version"] != SPEC["version"]):
        raise ValueError("Unreviewed source policy or endpoint")


def verify_source(cases, files, release, dictionaries, project):
    """The reference covers every case, nested entity and file from two live queries."""
    policy_check()
    origin = POLICY["source_policy"]
    digests = POLICY["source_checksums"]
    if (release != origin["release"] or sha(encode(cases + files)) != origin["snapshot_id"]
            or sha(encode({k: v["sha256"] for k, v in dictionaries.items()})) != digests["dictionary_set"]
            or sha(encode(project["aggregations"])) != digests["project_facets"]):
        raise ValueError("Unverified or mixed GDC source")


def verify_fixture(example, declaration):
    """The independent two-row example is development-only, regardless of caller flags."""
    policy_check()
    fixture = POLICY["fixture_policy"]
    if (encode(declaration) != encode(fixture) or sha(encode(example)) != fixture["snapshot_id"]
            or len(example["examples"]) != fixture["synthetic_record_count"]):
        raise ValueError("Unverified fixture or origin mismatch")
    validate_example(example)
    return fixture["warning"]


def lineage(cases, files, cohort):
    """Rebuild eligible lineage from verified inputs in memory on every audit and replay."""
    policy_check()
    origin = POLICY["source_policy"]
    if sha(encode(cases + files)) != origin["snapshot_id"]:
        raise ValueError("Unknown clinical or assay metadata")
    people = {c["case_id"]: c for c in cases}
    assays = {f["file_id"]: f for f in files}
    records = []
    for row in cohort["decisions"]:
        if row["decision"] != "eligible":
            continue
        case = people[row["case_id"]]
        dx = index_diagnosis(case)
        file = assays[row["file_id"]]
        if dx is None or dx["diagnosis_id"] != row["diagnosis_id"]:
            raise ValueError("Missing or substituted index diagnosis")
        label = nodal_label(dx["ajcc_pathologic_n"], dx["ajcc_staging_system_edition"])
        if label != row["labels"]["nodal7"]:
            raise ValueError("Outcome differs from clinical pathology")
        keys = {k: row[k] for k in ("case_id", "sample_id", "aliquot_id", "file_id", "diagnosis_id")}
        hashes = dict(case=sha(encode(case)), diagnosis=sha(encode(dx)), file=sha(encode(file)),
                      gdc_md5=file["md5sum"], expression=row["assay_sha256"],
                      receipt=row["receipt_sha256"], endpoint=POLICY["endpoint_sha256"])
        records.append(dict(origin, **keys, label=label, measurement_origin="GDC.STAR",
                            parent_artifact_ids=[origin["snapshot_id"], hashes["case"],
                                                 hashes["receipt"], hashes["diagnosis"]],
                            source_checksums=hashes))
    if (not records or len({r["case_id"] for r in records}) != len(records)
            or Counter(r["label"] for r in records) != cohort["classes"]["nodal7"]):
        raise ValueError("Inconsistent membership or label distribution")
    return dict(origin, authorization=POLICY["authorization"], policy_sha256=POLICY_SHA,
                source_checksums=POLICY["source_checksums"],
                parent_artifact_ids=[origin["snapshot_id"], POLICY["endpoint_sha256"]], records=records)


def _compare_replay(recorded, rebuilt):
    """Internal equality check only. Origin is established by the CLI's full source replay."""
    policy_check()
    if encode(recorded) != encode(rebuilt):
        raise ValueError("Replay differs from verified source evidence")
