"""Artificial BRCA-shaped inputs only. No values were taken from research records."""
from __future__ import annotations

from src.data.adapters.brca.research_loader import Policy, SCHEMA


def synthetic(counts=(10, 10), *, calendar=False):
    """Construct binary, multiclass or deliberately imbalanced synthetic records."""
    labels = ("zeta", "alpha", "beta", "delta")[:len(counts)]
    if not 2 <= len(counts) <= 4:
        raise ValueError("fixture supports two to four classes")
    policy = Policy(
        "synthetic-endpoint-v1", "fixture_class", labels,
        {str(i): name for i, name in enumerate(labels)},
        {"signal": "numeric", "noise": "numeric", "channel": "categorical",
         "empty": "numeric"}, ("fixture_proxy",), {"kind": "artificial"},
        "earliest", "iso_date" if calendar else "days",
    )
    clinical, assays = [], []
    for j, count in enumerate(counts):
        for k in range(count):
            i = len(clinical)
            keys = dict(case_id=f"art-case-{i:03}", participant_id=f"art-person-{i:03}",
                        is_synthetic=True)
            clinical.append(dict(**keys, index_time="2020-02-29" if calendar else 0,
                                 labels={"fixture_class": str(j), "follow_up": i + 100}))
            assays.append(dict(
                **keys, specimen_id=f"art-spec-{i}", aliquot_id=f"art-aliquot-{i}",
                collected="2020-02-26" if calendar else -3,
                available="2020-02-28" if calendar else -1,
                descriptors={"kind": "artificial"},
                features={"noise": None if k == 0 else (k * 7) % 11,
                          "empty": None, "signal": j * 10.0 + k / 10,
                          "channel": ("art-a", "art-b")[k % 2]},
            ))
    return dict(schema_version=SCHEMA, snapshot_id="synthetic-snapshot-1",
                is_synthetic=True, time_unit=policy.time_unit,
                clinical=clinical, assays=assays[::-1]), policy
