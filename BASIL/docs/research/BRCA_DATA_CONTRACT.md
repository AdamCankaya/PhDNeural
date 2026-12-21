# BRCA development data contract 0.1.0

This provisional B-to-C interface supports synthetic integration for #492. It carries one development fold and contains no independent test records. Research use requires the reviewed A2 contract and split policy. All class names and ordering come from that contract.

## Fold payload

The planned `src.data.preprocessing.brca.DevelopmentFold.as_kwargs()` returns the following fields. Agent C can consume the dictionary without importing B. Each row represents one participant. Let n and m be training and validation sizes and p the number of transformed features. All three dimensions must be positive.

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
