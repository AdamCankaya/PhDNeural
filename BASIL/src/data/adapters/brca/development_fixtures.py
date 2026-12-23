"""Artificial BRCA-shaped inputs only. No values were taken from research records."""
from __future__ import annotations

from .research_loader import Policy, SCHEMA
from .b_provenance import WARNING, shared_digest


def synthetic(counts=(10, 10), *, calendar=False, scenario="base", stress=()):
    """Construct binary, multiclass or deliberately imbalanced synthetic records."""
    if (type(calendar) is not bool or type(counts) not in (tuple, list)
            or not 2 <= len(counts) <= 4 or any(type(n) is not int or not 0 <= n <= 500 for n in counts)
            or scenario not in ("base", "repeat", "flow", "labels", "future", "tie", "stress", "permute_labels")
            or type(stress) not in (list, tuple) or any(type(k) is not int or not 0 <= k < sum(counts) for k in stress)):
        raise ValueError("unknown development recipe")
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
    assays.reverse()
    if scenario in ("repeat", "flow"):
        assays.append(dict(assays[0], specimen_id="art-extra", aliquot_id="art-repeat",
                           collected=-4, available=1 if scenario == "flow" else -1))
        if scenario == "flow":
            assays[1]["descriptors"]["kind"] = "other"
            del clinical[0], assays[3]
    if scenario == "labels":
        clinical[0]["labels"]["fixture_class"] = "unknown"
        clinical[1]["labels"]["fixture_class"] = None
    if scenario == "future":
        clinical[0]["labels"]["follow_up"] = 999
    if scenario == "permute_labels":
        if len(stress) < 2 or len(set(stress)) != len(stress):
            raise ValueError("label rotation needs distinct artificial rows")
        rotated = [clinical[i]["labels"]["fixture_class"] for i in stress]
        for i, label in zip(stress, rotated[1:] + rotated[:1], strict=True):
            clinical[i]["labels"]["fixture_class"] = label
    for i in (() if scenario == "permute_labels" else stress):
        features = assays[-1 - i]["features"]
        signal = features["signal"]
        if scenario == "stress":
            features.update(signal=-signal, noise=signal * 1e8, channel="new", empty=1e10)
        elif scenario == "tie":
            features.update(noise=signal)
        else:
            raise ValueError("stress rows require a matching synthetic scenario")
    recipe = [list(counts), calendar, scenario, list(stress)]
    source = "B independent artificial generator/1"
    snapshot = shared_digest([source, recipe, clinical, assays])
    for table, rows in (("clinical", clinical), ("assay", assays)):
        for record in rows:
            record["origin"] = dict(data_origin="synthetic", source=source, snapshot_id=snapshot,
                                    label_origin="fabricated", measurement_origin="fabricated",
                                    sha256=shared_digest([table, record]))
    return dict(schema_version=SCHEMA, snapshot_id=snapshot, recipe=recipe, warning=WARNING,
                is_synthetic=True, time_unit=policy.time_unit,
                clinical=clinical, assays=assays), policy
