# R13 synthetic source and parent v1.0.0

**SYNTHETIC · DEVELOPMENT ONLY · INELIGIBLE FOR SCIENTIFIC EVIDENCE**

This is a separate source for exercising the proposed A2 support boundary. No clinical dates, observed outcomes, real partitions or learned statistics enter either scenario. No acquisition, clinical eligibility, model performance or scientific approval follows from a successful replay.

| Scenario | pN0 | pN1-3 | Source SHA-256 | Parent SHA-256 |
|---|---:|---:|---|---|
| k4 | 117 | 131 | `ee61a20b691997baa5c991a195a3193331ad6f01a3f9adbda60d5ad33c4bc4b2` | `e14b3dfa0bbd263cd20399264c81ff87235daec5412df509e6994f91685f528e` |
| k5 | 125 | 131 | `b9fd97ec41146dd704b327f8c833fb32bf4d8b75ed256a9544822f85f5f97161` | `ec15ae9e56bd2cc93c09c1952a01806960d48bcec12678082a19a55efdd849f2` |

## Rebuild independently

Use [r13_source.py](../../src/data/adapters/brca/r13_source.py) in the BASIL package. At the repository root run `.venv\Scripts\python.exe -m pytest -q --tb=short --maxfail=3 BASIL/tests/test_brca_r13_source.py`. No network or private files are required.

1. Call `source = r13_source(scenario)`, then `parent = r13_parent(source)`. Before each reuse call `verify_r13_parent(source, parent)` and consume the returned fresh parent. Compare both complete hashes above against independently trusted pins. A caller-supplied digest cannot establish trust.
2. Hash UTF-8 bytes of Python `json.dumps(value, sort_keys=True, allow_nan=False) + "\n"` with standard separators and ASCII escaping. Preserve exact JSON types, feature order and record order. Each scenario uses ascending zero-based indices and six distinct `SYN-R13-{scenario}-{kind}-{i:04d}` identities per row. See the [identifier boundary](../../docs/data/brca_R13_identifiers.md).
3. Hash `["brca-r13/1", scenario, i, field]` as above. Assign seventh-edition N0 to the lowest label hashes (field `label`) up to the indicated pN0 count and N1 to the rest. Break ties by index. Apply [the provisional endpoint](endpoint.schema.json) for string labels in the stated order. For each of four fabricated feature names ENSG90000000000.1 through ENSG90000000003.1, use that name as field and divide the first six hexadecimal digits interpreted as an integer by 65536. These finite nonnegative TPM stand-ins have no biological interpretation. No identifier, hash or label is a feature.
4. The parent binds `scenario`, `snapshot_id` (source digest), `endpoint_id`, `endpoint_version`, `endpoint_sha256`, `synthetic_record_count` and ordered `records`. Per row, hash the entire row, then separately `[feature_names, tpm_unstranded]` and `[edition, ajcc_pathologic_n, label]` as `record_sha256`, `measurement_sha256` and `label_sha256`. The same `brca-r13-{scenario}/1.0.0` identifies source, measurement_origin and label_origin. Ordered `parent_artifact_ids` contain source, endpoint and provenance policy hashes. Bind the full parent hash separately to avoid self-reference.
5. Both schemas (`brca-r13-source/1.0.0` and `brca-r13-parent/1.0.0`) retain the permanent warning, synthetic origin and development-only purpose. Fallback, research eligibility, research split, training and scientific release flags stay false. Reject any change, including extra fields, reordered records or mixed scenarios. Never use the legacy fixture verifier as a substitute.

## Handoff and limits

Under [Ada's proposed interface](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8202763819), Ada independently pins both artifacts and issues a separate synthetic development receipt per scenario using `a2-proposed-1` and seed 72. Max must independently rebuild the same source and match each live receipt before replay, with training-only standardization and no imputation. Sentinel independently verifies the combined revisions. Neither these functions nor a matching digest issues a receipt, chooses a fold count, admits an archived projection or enables research. Changes require new reviewed pins and coordinated re-verification.
