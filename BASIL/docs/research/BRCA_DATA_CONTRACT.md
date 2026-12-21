# BRCA development data contract 0.1.0

This provisional B-to-C interface supports synthetic integration for #492. It carries one development fold and contains no independent test records. Research use requires the reviewed A2 contract and split policy. All class names and ordering come from that contract.

## Fold payload

The `src.data.preprocessing.brca.DevelopmentFold.as_kwargs()` returns the following fields. Agent C can consume the dictionary without importing B. Each row represents one participant. Let n and m be training and validation sizes and p the number of transformed features. All three dimensions must be positive.

| Key | Python type and shape | Invariant |
| --- | --- | --- |
| `X_train`, `X_valid` | NumPy float64 arrays (n, p), (m, p) | Finite. Both use the same fitted order in this fold. |
| `y_train`, `y_valid` | NumPy Unicode arrays (n,), (m,) | Class names from `class_labels`, aligned by row with X and IDs. No implicit integer or alphabetic ordering. |
| `train_participant_ids`, `valid_participant_ids` | Tuples of str, lengths n and m | Nonblank, unique, disjoint case keys. Private. |
| `feature_names` | Tuple of p unique strings | Training-derived column order. May differ between folds. |
| `class_labels` | Tuple of two or more unique strings | Caller-supplied order. Probability column j corresponds to element j. |
| `fold_id`, `seed` | Nonnegative Python int | Zero-based development fold and explicit reproducibility seed. |
| `endpoint_version`, `split_version`, `snapshot_id` | Nonblank str | Exact definitions and source identity. |
| `is_synthetic` | Python bool | True for every fixture. Never inferred from missing data. |

Use an explicit label lookup such as `{label: j for j, label in enumerate(class_labels)}` when a model needs integer targets. Keep probability columns in that order. Predictions are paired by participant, fold and seed. Training and validation must each contain every declared class. Both models receive the same fold. No fitted state, target components, sample types, absolute paths or test identifiers belong in this payload.

Fail closed on inconsistent dimensions, membership, labels, versions, feature axes or non-finite transformed values. A failing fold invalidates the run. Do not infer a positive class, convert unknown labels, reduce the number of folds or substitute demonstration inputs.

## B1 normalized input schema

Import `Policy`, `read_snapshot` and `load_cohort` from `src.data.adapters.brca.research_loader`. The source adapter must normalize a reviewed snapshot first. The loader accepts a Python dictionary or the output of `read_snapshot(path)`. JSON objects with duplicate keys fail. A missing path raises `FileNotFoundError`. There is no default data source.

| Object | Exact keys and meaning |
| --- | --- |
| Root | `schema_version="brca-input/1"`, nonempty `snapshot_id`, boolean `is_synthetic`, `time_unit`, nonempty arrays `clinical` and `assays` |
| Every row | Nonblank canonical strings `case_id` and `participant_id` in one-to-one correspondence. Literal `is_synthetic` must match the root and the explicit execution mode. |
| Clinical | Common keys plus `index_time` and `labels`. Exactly one record per case. The endpoint field is a literal dictionary key, including any dots. Only its value is read. Other outcome metadata cannot enter X. |
| Assay | Common keys plus globally unique `specimen_id` and `aliquot_id`, `collected`, `available`, `descriptors`, `features`. Multiple distinct specimens may share a participant. Resolve duplicate files and aliquots upstream before this projection. |
| Time | All three instants share one reference and unit. Use integer offsets with `days` or strict YYYY-MM-DD strings with `iso_date`. Require collection at or before availability and availability at or before the prediction instant. Do not substitute receipt or procurement for expression availability. |
| Descriptors | Exactly the supplied string keys. Only a full match to `required_descriptors` qualifies. No descriptor becomes a predictor. |
| Features | Exactly one dictionary entry per allowlisted name. Numeric values are finite JSON numbers converted to float64. Categorical values are nonempty strings. Only null denotes missing. Column order follows the policy, independent of JSON key order. |

`Policy` binds an endpoint version, source field, ordered class names, exact source-string mapping, ordered feature-name to type mapping (`numeric` or `categorical`), additional forbidden features, required specimen descriptors, selection strategy and time unit. Mapping values must cover exactly the declared classes. Names are screened for collisions, known label and follow-up fields, and specified proxies. An approved source allowlist is still essential. Field names cannot prove provenance or timing.

With `selection="unique"` a second eligible specimen fails. For `earliest` and `latest`, use the requested collection extreme and reject ties. Only use a strategy approved for that endpoint. The A2 v1 synthetic bridge uses a separate UUID policy. Never substitute a chronological choice for it.

Unmatched records and unmapped or missing labels raise `ValueError` by default. Only an explicit `allow_unmatched=True` or `exclude_invalid_labels=True` enables the corresponding exclusions. Reject ambiguous identities even in exclusion mode. A fully excluded cohort fails. Treat invalid inputs, numerical overflow, an unsupported contract or an incompatible artifact as a failed run.

### Output and reconciliation

`Cohort.schema` binds the source snapshot, input schema version, endpoint version, flag, ordered classes and column types. `Cohort.rows` is sorted by case key and contains one `Observation(case_id, participant_id, specimen_id, aliquot_id, label, values)` per included person. `Flow` counts clinical cases and molecular records separately. For each input table, the sum of its disjoint exclusions plus `included` equals its row count. A person can contribute multiple excluded assays. Invalid labels take precedence over descriptor and availability exclusions on linked assays. Only observed reasons appear. `missing_per_feature` describes included rows before imputation. Do not use cohort-wide missingness to choose features.

### Provisional A2 bridge

`src.data.adapters.brca.provisional` accepts the reviewed v1.0.0 **synthetic** example and supplied schema. `synthetic_projection` checks the edition, explicit mapping, ordered classes, unique participant keys, versioned ENSG names and nonnegative finite `tpm_unstranded` values. It returns a schema and tuples of (key, label, values). The example lacks verified dates and clinical joins, so this function cannot produce an eligible cohort. `select_uuid` takes preverified eligible (sample, aliquot, file) UUID triples from one case and returns the ascending minimum before outcomes are read. An unresolved link or failed selected assay must stop integration. `propose_split` takes explicit synthetic counts and seed, calculates the largest permitted feasible count under the supplied rule and returns a proposal only. Reservation always takes an explicit fold count.

See [the pipeline guide](BRCA_DATA_PIPELINE.md) for a runnable example, private replay, limitations and the acceptance boundary.
