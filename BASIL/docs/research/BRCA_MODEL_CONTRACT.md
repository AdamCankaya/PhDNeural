# BRCA development model contract 0.2.0

This provisional interface covers synthetic verification for [#492](https://github.com/AdamCankaya/PhDNeural/issues/492).
It consumes [B's fold contract 0.1.0](https://github.com/AdamCankaya/PhDNeural/blob/38ffefd5e9eb344042a04f6fa0b37a7be6a07962/BASIL/docs/research/BRCA_DATA_CONTRACT.md).
A2 has not frozen a prediction target or granted research approval. The library rejects research payloads.

## C1 · Two fixed CPU baselines

With `BASIL` on the import path, adapt an explicit synthetic development fold from B.

```python
from src.models.brca_baselines import Fold, fit_pair

fold = Fold(**development_fold.as_kwargs())
pair = fit_pair(fold, model_seed=31)
for fit in (pair.elastic_net, pair.mlp):
    assert fit.probabilities.shape == (len(fold.y_valid), len(fold.class_labels))
```

`Fold` accepts exactly the B keys. Both X matrices are finite NumPy float64 with identical ordered feature columns within a fold. The y arrays are one-dimensional NumPy Unicode names. Each partition must contain all declared classes. The participant tuples identify distinct people within and across partitions. The caller supplies ordered feature and class tuples, zero-based integer fold ID, split seed, snapshot ID, endpoint and split versions, and literal `is_synthetic=True`. Keep participant identifiers and predictions private.

The model seed is a separate explicit unsigned 32-bit integer. Each call builds fresh CPU estimators. Training labels map to integer positions by the declared order, including for two classes. Row i in each float64 probability matrix belongs to validation ID i. Column j corresponds to `class_labels[j]`. Rows must be finite in [0, 1] and sum to one within absolute tolerance 1e-8. Each fit returns its iteration count and final unpenalized mean training log loss. A convergence warning, invalid input or non-finite result invalidates the run. No model selection, early stopping, test path or cached fit is provided.

| Synthetic reference | Fixed settings |
| --- | --- |
| Elastic net logistic regression | SAGA, C 1, L1 fraction 0.5, intercept, tolerance 1e-4, maximum 2,000 iterations |
| MLP | One dense hidden layer of width 32, ReLU, K logits, full-batch cross-entropy, Adam at 0.01, 40 epochs |
| Execution | CPU float64, one native thread during fitting, serial calls, explicit seeds, no validation feedback |

The settings are engineering fixtures. Research settings, resource ceilings and replay tolerances need approval before a comparison. B owns prediction-time eligibility, training-only feature selection, alignment and leakage checks. C's additional name checks catch known target/identifier fields but cannot establish collection time or detect disguised values. A caller passing a mislabeled matrix can defeat any check based on metadata alone.

## C2 · Paired out-of-fold predictions

Version 0.2.0 adds the development design, run and evaluation interfaces without changing C1. Use the reviewed [A2 binary specification](https://github.com/AdamCankaya/PhDNeural/blob/2ba8906febb0c2f9b63e561f09a570405706beca/BASIL/experiments/brca/endpoint.schema.json). It supersedes the original ordered-stage proposal. There is no ordinal scoring path for this binary endpoint.

```python
from src.evaluation.brca import BinaryPolicy, evaluate
from src.evaluation.brca_oof import Design, run_oof
from src.models.brca_baselines import Fold

policy = BinaryPolicy.from_endpoint(endpoint_spec)
folds = tuple(Fold(**f.as_kwargs()) for f in development_folds)
design = Design(
    validation=ordered_validation_rosters, feature_axes=fitted_feature_orders,
    class_labels=policy.class_labels, model_seeds=(13, 29), split_seed=split_seed,
    endpoint_version=policy.endpoint_version, split_version=split_version,
    snapshot_id=snapshot_id, revision=revision, is_synthetic=True,
)
run = run_oof(design, folds)
private_summary = evaluate(run, policy)
```

Supply `validation` from the independent **development-only** manifest and aligned labels. It is a tuple indexed by zero-based fold ID, each entry a tuple of ordered (participant ID, label name) pairs. Do not derive expectations from the predictions being verified. Supply `feature_axes` from B's training-only transformation records in the same fold order. Width and column identities may differ across folds. The split seed, endpoint, snapshot, split and code revision identify one design. All validation rosters must be disjoint, with complete class support. Every training set must be the corresponding complement with matching labels. Extra, missing or reordered validation participants and stale axes fail before fitting. This enforces roster membership. Only B can establish that the roster excludes the sealed partition.

Each private `Run` contains the design, per-fold hashes of the aligned IDs, labels, axes and feature matrices, a tuple of blocks and a deterministic SHA-256 run ID over the design, inputs and results. Each block contains one fold ID, one model seed, validation IDs and a pair of fits. Seeds repeat the same people and stay separate. Both fits use the same input fold. A failure discards the run. Validation checks the complete fold-by-seed grid, row identities, probabilities and digest before scoring. The digest detects accidental edits. It is neither proof of origin nor protection against deliberate relabeling.

### Private receipt and recovery

`record_run(design, folds, attempt=0)` runs the same path with instrumentation. Run serially in a dedicated process. It publishes a private JSON receipt to the ignored `BASIL/data/tcga/brca-c/synthetic-v1/<design digest>/<attempt>.json` using a same-directory temporary file and an exclusive hard link. Existing attempts are never replaced. Use a filesystem with hard-link support. The receipt includes membership, feature identities, versions, host and library details, wall time and peak Python-traced allocation. Successful receipts include hashes, iterations and training losses. Run failures record the exception class without raw messages. Invalid designs fail before recording. No estimator, raw matrix, probability array or test input is serialized. Treat even hashes and receipts as private.

Rebuild from the original verified snapshot, split and preprocessing records. Check code revision, settings, class order, software versions and input hashes, then use a fresh attempt. Preserve failures. The reference replay checks exact IDs, labels, class order, integer counts and predictions on the same CPU environment. Cross-platform bitwise reproducibility is unverified. The receipt measures Python allocations only. Integration must collect process peak memory including native libraries, enforce resource budgets and supply the approved storage and replay policy before research execution.

## C3 · Evaluation output

`BinaryPolicy.from_endpoint` verifies a SHA-256 digest of the complete A2 1.0.0 JSON specification from `2ba8906` using sorted keys and compact JSON. A revised specification requires explicit review and a new digest. C1 remains generic across class counts. C2 and C3 require the supported A2 version and exact binary order. For the provisional nodal status question the classes are pN0 and pN1-3 in that order. Column 1 is positive at probability **greater than or equal to 0.50**. The synthetic examples do not establish feasibility or clinical utility.

The JSON-compatible `brca-c/0.2.0` summary is **private**. It contains run and version metadata, split seed, class order, threshold and operator, metric directions, bootstrap settings and `by_seed`. Each seed has `folds` and `pooled`. Each slice contains n, positive prevalence, `elastic_net`, `mlp` and `mlp_minus_elastic_net`. Within each model, `metrics` holds the following values.

| Key | Definition |
| --- | --- |
| `auroc` | Primary. Positive-negative concordance with half credit for ties. Maximize. |
| `average_precision` | Sum of precision weighted by recall increments at distinct thresholds. Compare with prevalence. |
| `sensitivity`, `specificity` | Positive and negative recall respectively. |
| `positive_predictive_value` | Fraction of positive calls that are correct. Null with no positive calls. |
| `balanced_accuracy` | Mean of sensitivity and specificity. |
| `brier_score` | Mean squared positive probability error. Minimize. |

Each model also has `confusion_counts` and `confusion_row_fractions` with true classes on rows and decisions on columns. The counts reconcile to n. Pooled `plots` holds ROC coordinates, precision-recall coordinates and descriptive calibration in ten equal-width bins, left-inclusive with one included in the final bin. Only occupied bins appear, with index, support, mean predicted probability and observed fraction. All plot coordinates and small cells require disclosure review before any public display.

Pooled intervals are paired participant percentile intervals conditional on the fitted development models. Restart NumPy's default generator at seed 492 for each model seed. Draw n people with replacement 2,000 times. Keep each person's two predictions together. Recompute each metric and the MLP minus elastic net difference on the same draw. Report 2.5th and 97.5th percentiles using linear interpolation. Each `intervals` entry gives `valid`, `undefined` and `bounds`. Use null for undefined estimates and for intervals with fewer than 1,900 valid draws. AUROC and balanced accuracy require both classes. AP and sensitivity require positives, specificity requires negatives and PPV requires positive calls. Differences require both estimates. Lower differences favor the MLP only for Brier score. The intervals omit retraining and model-selection uncertainty.

## Verification and integration

From the repository root with the project environment installed, run the synthetic checks.

```powershell
.\.venv\Scripts\python.exe -m pytest -q --tb=short --maxfail=3 BASIL/tests/test_brca_baselines.py BASIL/tests/test_brca_evaluation.py
```

- C1 supports R1 and R2 with the fixed, deterministic fold interface. `tests/test_brca_baselines.py` covers ordered columns, validation perturbations, invalid inputs, convergence and replay.
- C2 supports R1 and R2 with paired synthetic development predictions and private receipts. `tests/test_brca_evaluation.py` checks changed rosters, incomplete grids, run integrity and paired replay.
- C3 supports R4 with hand-calculated confusion matrices and scores, independent reference calculations and bootstrap checks. No research result or public dashboard artifact is produced.
- A must confirm endpoint, timing, confounding controls, class support, feasibility and disclosure policy. B must supply approved training-only preprocessing and development manifests. Tiny fixtures deliberately exercise the code below proposed research support minima. They cannot authorize a split.
- Integration owns the runner, configuration, environment lock, code revision and resource monitoring. Freeze model settings, seeds, calibration support policy, numeric tolerances and storage controls before research. Keep the research guard until an approved integration change. Reporting requires its own vetted aggregate projection.

### Cross-track replay

After A and B are integrated, run the additional synthetic check with `.\.venv\Scripts\python.exe -m pytest -q --tb=short --maxfail=3 BASIL/tests/test_brca_model_integration.py`. It skips on a standalone C checkout without A2 or B3. The check uses only A's two toy expression vectors under artificial keys. It exercises B's temporary reservation and fold transformations, then requires both models and both seeds to reproduce the same evaluation. Repeated toy vectors are deliberately uninformative about generalization. No performance estimate from this exercise is research evidence.
