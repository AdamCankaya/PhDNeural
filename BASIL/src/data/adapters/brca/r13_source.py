"""Independent, synthetic-only R13 inputs. No loader receipt or research authority."""
from .endpoint import SPEC, nodal_label
from .provenance import POLICY, POLICY_SHA, policy_check
from .snapshot import encode, sha

_COUNTS = {"k4": (117, 131), "k5": (125, 131)}
_PINS = {
    "k4": "ee61a20b691997baa5c991a195a3193331ad6f01a3f9adbda60d5ad33c4bc4b2",
    "k5": "b9fd97ec41146dd704b327f8c833fb32bf4d8b75ed256a9544822f85f5f97161",
}
_IDS = ("participant", "case", "diagnosis", "specimen", "aliquot", "file")
_WARNING = "SYNTHETIC · DEVELOPMENT ONLY · INELIGIBLE FOR SCIENTIFIC EVIDENCE"


def _flags():
    return dict(data_origin="synthetic", is_synthetic=True, run_purpose="development_only",
                fallback_used=False, research_eligible=False, research_split=False,
                research_training=False, scientific_release=False, warning=_WARNING)


def _build(scenario):
    policy_check()
    if type(scenario) is not str or scenario not in _COUNTS:
        raise ValueError("Unknown synthetic R13 scenario")
    negative, positive = _COUNTS[scenario]
    indices = range(negative + positive)
    names = [f"ENSG{90000000000 + j}.1" for j in range(4)]

    def draw(index, field):
        return sha(encode(["brca-r13/1", scenario, index, field]))

    # Separate streams keep label assignment independent of measurement generation.
    negatives = set(sorted(indices, key=lambda i: draw(i, "label"))[:negative])
    records = []
    for i in indices:
        category = "N0" if i in negatives else "N1"
        ids = {f"{kind}_id": f"SYN-R13-{scenario}-{kind}-{i:04d}" for kind in _IDS}
        values = [int(draw(i, name)[:6], 16) / 65536 for name in names]
        records.append(dict(ids, edition=SPEC["edition"], ajcc_pathologic_n=category,
                            label=nodal_label(category, SPEC["edition"]), tpm_unstranded=values))
    return dict(_flags(), schema="brca-r13-source/1.0.0", scenario=scenario,
                endpoint_id=SPEC["endpoint_id"], endpoint_version=SPEC["version"],
                endpoint_sha256=POLICY["endpoint_sha256"], class_labels=list(SPEC["class_labels"]),
                feature_names=names, records=records)


def r13_source(scenario):
    """Generate fresh ordered records and check their independently pinned identity."""
    source = _build(scenario)
    if sha(encode(source)) != _PINS[scenario]:
        raise ValueError("Synthetic R13 source drift")
    return source


def _require_exact(value, expected):
    # JSON encoding alone silently accepts tuples and subclasses.
    if type(value) is type(expected):
        if type(expected) is dict:
            if all(type(k) is str for k in value) and value.keys() == expected.keys():
                for key in expected:
                    _require_exact(value[key], expected[key])
                return
        elif type(expected) is list:
            if len(value) == len(expected):
                for item, reference in zip(value, expected):
                    _require_exact(item, reference)
                return
        elif value == expected:
            return
    raise ValueError("Unverified synthetic R13 evidence")


def r13_parent(source):
    """Reconstruct evidence from trusted inputs, never from caller-supplied hashes."""
    if type(source) is not dict or any(type(k) is not str for k in source):
        raise ValueError("Invalid R13 source")
    verified = r13_source(source.get("scenario"))
    _require_exact(source, verified)
    scenario = verified["scenario"]
    snapshot_id = _PINS[scenario]
    records = []
    for row in verified["records"]:
        records.append({
            "record_sha256": sha(encode(row)),
            "measurement_sha256": sha(encode([verified["feature_names"], row["tpm_unstranded"]])),
            "label_sha256": sha(encode([row["edition"], row["ajcc_pathologic_n"], row["label"]])),
        })
    origin = f"brca-r13-{scenario}/1.0.0"
    return dict(_flags(), schema="brca-r13-parent/1.0.0", scenario=scenario,
                source=origin, label_origin=origin, measurement_origin=origin,
                snapshot_id=snapshot_id, endpoint_id=verified["endpoint_id"],
                endpoint_version=verified["endpoint_version"], endpoint_sha256=verified["endpoint_sha256"],
                parent_artifact_ids=[snapshot_id, verified["endpoint_sha256"], POLICY_SHA],
                synthetic_record_count=len(records), records=records)


def verify_r13_parent(source, parent):
    """Recheck both inputs on every use. Return only the rebuilt evidence."""
    expected = r13_parent(source)
    _require_exact(parent, expected)
    return expected
