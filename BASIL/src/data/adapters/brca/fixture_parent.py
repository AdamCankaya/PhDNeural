"""A1 fixture parent 1.0.0. Verify before projection, on reuse and before export."""
import json

from .provenance import POLICY, POLICY_SHA, verify_fixture
from .snapshot import encode, sha


def fixture_parent(example, declaration):
    """Rebuild from the pinned fixture. Parent hashes never authorize other inputs."""
    # Work only with the exact JSON values that pass the independent origin check.
    example = json.loads(encode(example))
    declaration = json.loads(encode(declaration))
    verify_fixture(example, declaration)
    parents = [declaration["snapshot_id"], POLICY["endpoint_sha256"], POLICY_SHA]
    records = []
    for row in example["examples"]:
        records.append({
            "record_sha256": sha(encode(row)),
            "measurement_sha256": sha(encode([example["feature_names"], row["tpm_unstranded"]])),
            "label_sha256": sha(encode([row["edition"], row["ajcc_pathologic_n"], row["label"]])),
        })
    return dict(declaration, schema="brca-fixture-parent/1.0.0", parent_artifact_ids=parents,
                records=records, research_split=False, research_training=False, scientific_release=False)


def verify_fixture_parent(example, declaration, parent):
    """Always recheck source bytes and all fields. Return fresh evidence, never caller flags."""
    expected = fixture_parent(example, declaration)
    if encode(parent) != encode(expected):
        raise ValueError("Unverified fixture parent or attempted promotion")
    return expected
