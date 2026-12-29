# BRCA development model contract 1.0.0

**SYNTHETIC ? DEVELOPMENT ONLY ? INELIGIBLE FOR SCIENTIFIC EVIDENCE**

This provisional contract addresses [P0 H4 and M2](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7904788830) for C under #492. There is no research, disclosure or publication authorization. The only accepted data are independently fabricated controls. Every source, fold and output remains restricted to development.

## Migration from 0.2.0

This is a breaking change. Bare `Fold(**payload.as_kwargs())`, copied models, external checkpoints, old receipts and cached runs are rejected. Never upgrade an old artifact by adding metadata. Rebuild the synthetic controls in a fresh isolated process. No C API reads a user-selected path, writes a receipt to a patient tree, loads a checkpoint or enables a research mode.

| Boundary | Verification before use |
| --- | --- |
| A fixture | Verify the complete A2 specification, companion and shared digest. Call A's `verify_fixture_parent`, which invokes `verify_fixture` and rebuilds ordered measurement and label parents. Match the pinned parent, permanent warning and eligibility denials. |
| B development | Require the independently reviewed development receipt for the synthetic recipe below. It binds the versioned policy, schema, membership, labels, ordered feature values and validation assignments. B rechecks membership on partition. A generic snapshot or self-declared receipt fails. |
| B preprocessing | Require the exact training case order. Refit the declared synthetic standardization from training rows only, compare the entire fitted state and both transformed partitions, and construct C's fold from the fresh result. |
| C training | Revalidate the live fold before fitting. Bind the fixed configuration, seed, training and validation identities, feature order, model parameters and ordered prediction content to each private receipt. |
| C comparisons | Check the complete paired grid, live run integrity, model and fold evidence, parent consistency, labels and order before scoring. Recompute a supplied summary before reuse or preparation of development metadata. |

The integrated recipe targets [A 496d0977](https://github.com/AdamCankaya/PhDNeural/commit/496d0977d9a613bc5fee814301ecb5d38af1b911) and [B cb33b9a](https://github.com/AdamCankaya/PhDNeural/commit/cb33b9a18adb7dee4039af357696b08ea745814f). B's 0.1.0 fold dictionary alone cannot supply P0 evidence. The C adapter requires the original verified A parent, B 0.2.0 development receipt, restricted development object, fitted state and payload together. Any changed upstream recipe or API requires replay and review. No unsupported branch silently falls back to a toy fixture.

## M2 ? Shared endpoint identity

`src/models/brca_provenance.py` recomputes the complete validated specification using A's provenance v1.0.0 serialization.

```python
wire = (json.dumps(spec, sort_keys=True, ensure_ascii=True, allow_nan=False) + "\n").encode("utf-8")
endpoint_sha256 = hashlib.sha256(wire).hexdigest()
```

The shared SHA-256 is `445bd88a88c0b5ac25428b1af1ba2127d885085844a73f1d66f0258b373e600d`. The bytes use default Python separators, one space after each colon and comma, and exactly one terminal LF. Never hash formatted file bytes. The older compact JSON digest is private to the local policy equivalence check. It cannot satisfy a shared digest field. The standalone regression vector under `tests/fixtures/brca_c/` is the reviewed public policy from A, with no patient records. Combined replay uses the actual A files.

## C1 ? Two fixed CPU baselines

```python
from src.models.brca_bridge import verified_fold
from src.models.brca_baselines import fit_pair

fold = verified_fold(spec=spec, companion=companion, example=example, parent=parent,
                     development=development, receipt=receipt, fitted=fitted, payload=payload)
pair = fit_pair(fold, model_seed=13)
```

Both X matrices are finite NumPy float64 with identical ordered feature columns within a fold. The y arrays are one-dimensional NumPy Unicode names. Each partition must contain all declared classes. The participant tuples identify distinct people within and across partitions. The caller supplies ordered feature and class tuples, zero-based integer fold ID, split seed, snapshot ID, endpoint and split versions, and literal `is_synthetic=True`. Keep participant identifiers and predictions private.

The model seed is a separate explicit unsigned 32-bit integer. Each call builds fresh CPU estimators. Training labels map to integer positions by the declared order, including for two classes. Row i in each float64 probability matrix belongs to validation ID i. Column j corresponds to `class_labels[j]`. Rows must be finite in [0, 1] and sum to one within absolute tolerance 1e-8. Each fit returns its iteration count and final unpenalized mean training log loss. A convergence warning, invalid input or non-finite result invalidates the run. No model selection, early stopping, test path or cached fit is provided.

| Synthetic reference | Fixed settings |
| --- | --- |
| Elastic net logistic regression | SAGA, C 1, L1 fraction 0.5, intercept, tolerance 1e-4, maximum 2,000 iterations |
| MLP | One dense hidden layer of width 32, ReLU, K logits, full-batch cross-entropy, Adam at 0.01, 40 epochs |
| Execution | CPU float64, one native thread during fitting, serial calls, explicit seeds, no validation feedback |

The settings are engineering fixtures. Research settings, resource ceilings and replay tolerances need approval before a comparison. B owns prediction-time eligibility, training-only feature selection, alignment and leakage checks. C's additional name checks catch known target/identifier fields but cannot establish collection time or detect disguised values. A caller passing a mislabeled matrix can defeat any check based on metadata alone.

## C2 · Paired out-of-fold predictions

A2 1.0.0 supersedes ordered stage with provisional retrospective binary nodal characterization. Build the folds through the verified interface above. B retains the sealed partition. C consumes only the development roster, never a holdout accessor.

```python
from src.evaluation.brca import BinaryPolicy, evaluate
from src.evaluation.brca_oof import Design, run_oof
from src.models.brca_bridge import verified_fold

policy = BinaryPolicy.from_endpoint(endpoint_spec)
folds = tuple(verified_fold(**record) for record in verified_inputs)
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

### Private receipts, model lifecycle and recovery

`record_run(design, folds, attempt=0)` returns private in-memory diagnostics in `run.receipt`. It records versions, elapsed time, Python-traced peak allocations, model configuration, fit status by successful completion, iterations, losses and hashes. Failures propagate to the caller and invalidate the run. For a verified attempt the exception carries a private in-memory `development_failure` record with a failure class and parent identities. Integration owns independent failure logs and process-level memory limits. No C artifact is persisted. Keep even hashes and toy memberships private.

Only trusted reviewed Python code may issue live C objects. A process-local registry binds each issued object to its content. Copies, reconstruction from dictionaries, in-place edits, mixed parents and stale runs fail checks. Private objects reject pickle serialization. Fitted estimators are transient and carry training provenance. They never cross the public API. No model or checkpoint loader is supported. Restart by rebuilding from verified source fixtures. This protection assumes trusted code and an isolated process. Python object checks cannot enforce operating-system access controls or prevent arbitrary code from bypassing the library. Integration owns identities, storage and mounts, shared authorization, CI and independent release checks.

## C3 · Evaluation output

The positive class is pN1-3 in column 1 after pN0. Call positive at probability **greater than or equal to 0.50**. The same threshold and class order apply to both models. A changed endpoint requires review and a new pinned identity.

The in-memory `brca-c/1.0.0` summary is **private**. It contains run and version metadata, split seed, class order, threshold and operator, metric directions, bootstrap settings and `by_seed`. Each seed has `folds` and `pooled`. Each slice contains n, positive prevalence, `elastic_net`, `mlp` and `mlp_minus_elastic_net`. Within each model, `metrics` holds the following values.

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

### Reuse and reporting boundary

`evaluate` returns a live `PrivateSummary` with a read-only view. JSON and pickle serialization of the full summary fail. `verify_summary(run, policy, candidate)` recomputes the summary from its verified live parent, including every interval, undefined count and warning. A standalone JSON copy has no authority. `report_metadata` emits only restricted development metadata with a digest link. Verify the complete projection with `verify_metadata` on reuse. Any changed warning, eligibility or parent invalidates it. Keep all scores, curves, counts, membership, prediction arrays and receipts inside the private development environment. No disclosure-reviewed output is available. `reject_release` denies all research and publication requests. Integration must enforce independent checks at every downstream entry point. Never use a renamed demonstration result in a dashboard, paper or committee submission.

## Synthetic replay extension 1.1.0

The A and B inputs, C fold contract, `brca-c/1.0.0` summary and existing `replay` return values remain compatible. This extension adds an opt-in, in-memory completion record and a descriptive sensitivity check. All outputs carry **SYNTHETIC · DEVELOPMENT ONLY · INELIGIBLE FOR SCIENTIFIC EVIDENCE**. No public aggregate, protected experiment, benchmark or paper is authorized.

### Execution and failure handling

1. In the merged tree, C's integration test verifies the A example and companion, calls B's `replay_a_cohort()`, reserves only the artificial split in a new `SyntheticArchive`, and reopens development with the reviewed receipt. C never requests the excluded rows. The generic B loader's repeated-observation recipe is a separate boundary test with a different endpoint. It cannot supply the A fixture.
2. For each of four folds B fits standardization on the training complement only. C independently reconstructs that transform, verifies the two ordered axes and checks membership and labels. Split seed 42 and model seeds 13 and 29 are fixture settings. Both fixed recipes start fresh and run serially on CPU. No search or validation feedback. Nonconvergence, invalid probabilities, negative or non-finite loss and invalid iteration counts stop the pair.
3. Call `run, summary, receipt = record_experiment(design, folds, policy, attempt=1)` from `src.evaluation.brca`. The input design and folds are the same as for `run_oof`. The full training and evaluation grid must pass, including independent summary recomputation, before a live `Completion` can exist. Always call `verify_completion(run, policy, summary, receipt)` before reuse. A training-only receipt, another attempt, a mutable copy or an altered diagnostic fails validation. No cache import or resume from partial predictions is available.
4. `c-completion/1` binds the restricted parent lineage, run, attempt, training receipt digest, summary digest and per-seed diagnostics. The fit receipts retain parameter and prediction hashes. The training stage records versions, configuration, elapsed seconds and peak Python allocations. Completion timing starts at model preflight and ends after scoring and verification. Peak process memory is the lifetime high-water mark in bytes, including native allocations and earlier imports. Run in a fresh process for comparable measurements. Neither measure enforces a scheduler quota.
5. Failures and interruptions propagate. Inspect the private `development_failure` attached to a caught exception for stage, attempt, exception class and time. Never publish exception text or a receipt. A hard process kill can leave no record at all. Missing live completion always means incomplete. Discard the attempt and repeat from the verified fixture. Sentinel owns durable failure logging, resource limits, environment locking, shared runner and isolation controls.

### Statistical interpretation

The primary provisional contrast stays pooled out-of-fold MLP AUROC minus elastic net AUROC separately for each initialization. Identical participant draws apply to both models and labels. Restart the same generator at 492 per seed. Do not combine repeated seeds, visits or folds as independent observations. The 95% conditional intervals omit refitting, split, site and selection uncertainty.

Following [Sage's review](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7946497883), `within_fold_auroc` gives a private sensitivity check per seed. Multiply each fold AUROC by the number of positive-negative pairs in that fold and divide the summed concordance by the total same-fold pairs. Ties receive half credit. The implementation sums integer half-pair counts. It flags a tie in either contrast or a change in direction as unstable. Every planned fold must have both classes. No interval or winner is assigned to the diagnostic. Its use in any research plan is undecided.

### Reproduction

Use an isolated project environment from the repository root with the dependencies in `BASIL/docker/requirements.txt` plus pytest. In the tested Windows environment Python 3.14.8, NumPy 2.5.5, SciPy 1.18.1, scikit-learn 1.10.0, PyTorch 2.16.0 and pytest 9.2.0 ran the synthetic checks. The scikit-learn regularization argument is recorded explicitly. The existing C=1 corresponds to alpha=1 for 1.10. Replay expects identical predictions and content hashes within this environment, excluding timestamps, resource use and attempt metadata. Cross-platform bitwise identity remains unverified.

```powershell
.\.venv\Scripts\python.exe -m pytest -q --tb=short --maxfail=3 BASIL/tests/test_brca_baselines.py BASIL/tests/test_brca_model_integration.py BASIL/tests/test_brca_evaluation.py BASIL/tests/test_brca_model_provenance.py
```

The named positive replay and hostile tests exercise the C-owned entry point. Shared `scripts/run_brca_preview.py` and `experiments/brca/preview.yaml` were absent at main `30cd374`. [Agent 04 retains these paths](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7946505603). Review the candidate again when B's development receipt, A's fixture or the shared execution interface changes.

## Live B-to-C verification and fixed recipes · synthetic revision 1.2.0

This C evidence revision keeps the **B-to-C/1.0.0** inputs, **A2 v1.0.0** provisional endpoint and `c-completion/1` format. It adds receipt configuration fields and a private diagnostic relationship. Earlier run hashes cannot be reused. The research gates stay closed. No cached or copied object becomes an issued artifact by recomputing a checksum.

### Population and provenance

1. Atlas owns eligibility and chronology. The proposal concerns retrospective archived primary tumor characterization, AJCC seventh-edition regional nodal status. It carries no prospective or pre-staging claim. Ada supplies one selected observation per case with a one-to-one participant cross-check. C uses ordered case keys, preserves the mapping and never reselects samples, infers treatment status or fills missing observations. An archived specimen decision alone is insufficient input.
2. Authenticate the reviewed source, companion, label source, snapshot, endpoint, split and development receipt. Refuse independent-test assignments and any other origin. B's `verify_payload(development, receipt, fitted, payload)` must accept the live state, wrapper and all four array parents before C reconstructs anything. B validates issuance before its own transform replay. A failure raises and produces no C fold, fit or summary.
3. Refit the **fixed** standardization policy on the ordered training complement. Independently compare fitted statistics, feature selection, transformation lineage, labels, feature order and dimensions with the rebuilt fold. Only rebuilt arrays enter C. Even a valid B issuance under another policy fails. Missing retained values and all-missing columns fail. No imputation, alternate feature selection or batch adjustment is enabled here.
4. Verify a complete independent roster before training. Both fixed models share the same fold and seed. Require one paired probability row per case per seed with class columns `pN0`, `pN1-3`. Reject nonfinite or invalid probabilities, missing classes, labels inconsistent with the case key, duplicate or incomplete folds, missing seeds, changed order or foreign artifacts. Any failed model invalidates the comparison. Preserve the failure privately. Do not substitute cases, folds or seeds.
5. Keep the permanent synthetic warning, parent identities and research, evidence and publication denials through training, predictions, summaries and completion. No holdout access, real-data support, persistence or scientific release follows from passing these checks.

### Baselines and interpretation

The roadmap groups both fixed models under C1 and paired execution under C2. The engineering work packages also verify elastic net and the MLP separately. No model settings are selected using outer predictions.

- `elastic-net/1` uses logistic loss and a mixed L1/L2 penalty. The pinned scikit-learn 1.10 implementation uses regularization strength alpha 1, corresponding to inverse strength C 1 on earlier supported versions. Record which argument is used. SAGA receives the explicit model seed and convergence warnings are fatal.
- `fixed-mlp/1` uses fresh CPU float64 linear layers with PyTorch default initialization under the model seed, input width from the verified axis, 32 ReLU hidden units and two logits for this endpoint. Full-batch Adam starts with fresh state on each fold and seed. Cross-entropy uses logits and integer targets. Softmax yields ordered probabilities after epoch 40. No validation-driven checkpointing, stopping or tuning. Replays target the pinned software stack. Cross-platform bit equality is unproven.
- Report pooled out-of-fold AUROC per prespecified seed and MLP minus elastic net. Higher AUROC is preferable. Keep fold metrics descriptive. Do not select a model, setting, estimand or seed by these results. A threshold of 0.50 inclusive for the second column is provisional and lacks clinical validation. Calibration bins are descriptive. A lower Brier score is preferable.
- The private same-fit diagnostic compares pooled and within-fold signs using `agreement`, `reversal`, `pooled_only_tie`, `within_fold_only_tie` or `double_tie`. Support must match across models. Treat all but agreement as unstable. Do not infer superiority even on agreement. No extra interval. The reporting rule remains with Sage and qualified reviewers.
- Per seed the proposed conditional interval uses identical participant resampling indices for both fixed prediction vectors and labels. Use 2,000 draws, seed 492, linear percentile bounds at 2.5% and 97.5%, with a 1,900-valid-draw minimum separately for each measure and paired difference. An undefined denominator invalidates that estimate. Two available marginal intervals do not guarantee an available contrast. Visits, folds and seeds never inflate the participant count. Refitting, split, site and model-selection uncertainty are outside this calculation. Precision planning is not statistical power.

### Independent reproduction

Use the pinned project environment from the repository root. All inputs are independently fabricated. The first command checks four accepted control folds and six distinct equal-content refusals in each. The refusal controls cover the fitted state, payload wrapper, training and validation feature arrays and training and validation label arrays. Each copied array is substituted inside a fresh issued wrapper. No real data or participant output is needed.

```powershell
.venv/Scripts/python.exe -m pytest -q --tb=short --maxfail=3 BASIL/tests/test_brca_model_integration.py -k unissued
.venv/Scripts/python.exe -m pytest -q --tb=short --maxfail=3 BASIL/tests/test_brca_baselines.py BASIL/tests/test_brca_model_integration.py BASIL/tests/test_brca_evaluation.py BASIL/tests/test_brca_model_provenance.py
.venv/Scripts/python.exe -I BASIL/verification/companion.py
.venv/Scripts/python.exe -I BASIL/verification/replay.py
```

The positive recipe uses a small repeated artificial pattern. It cannot certify full-scale assay order, eligibility, ancestry or the proposed class support. Atlas and Ada must bind the selected sample, aliquot and file to the upstream source and prove the UUID versus collection-time choice and no replacement after a chronology exclusion. Sentinel independently reconciles exact A/B/C inputs, candidate pins and the mandatory combined gate. Research requires frozen endpoint and partition rules, access and provenance clearance, leakage and eligibility verification, passing isolation and contamination controls, independent acceptance and explicit human permission.

## R13 · Separate synthetic companion

**Synthetic development only. No scientific evidence or research authorization.**
C accepts the existing 20-case source only under its own four-fold recipe. That
fixture cannot establish support for `a2-proposed-1`. In particular, it is invalid
to reuse its receipt for a different assignment, even with identical source,
endpoint and feature identities. A B-issued fold proves issuance for its own
development population. C must also establish that the source and split are
authorized together before it can accept the fold.

### Reproduce the refusal checks

Run from a checkout containing the A and B adapters and this C test module.

```powershell
.\.venv\Scripts\python.exe -m pytest -q --tb=short --maxfail=3 BASIL/tests/test_brca_model_integration.py -k r13
```

The first check changes only the split seed on the original synthetic source.
B must stop it before issuing a development receipt. The second uses B's generic
artificial classes and measurements as negative controls. Counts alone drive
the proposal. With 131 in the larger class and fixture seed 72, 116 in the
smaller class must stop, 117 and 124 permit four folds, and 125 permits five.
C must reject each borrowed receipt on the unchanged original bundle.
Each of the 13 B-verified folds must fail C under both receipts. Median
imputation and dropping an empty column apply only to these generic controls.
Neither test reads a holdout, fits a model or creates a new trusted source.

### Positive replay prerequisites (pending)

1. Atlas and Sentinel identify the independently verified synthetic source
   and its canonical parent evidence. Preserve the retrospective A2 v1.0.0
   order `pN0`, `pN1-3` with the second class positive. Exclude unassigned
   archived projections. Never copy or relabel B's generic fixtures as A2.
2. Ada binds the complete participant and specimen mapping, snapshot and
   endpoint digest to a unique ordered versioned ENSG axis. Require complete,
   finite, nonnegative TPM before preprocessing. Missing measurements stop
   the replay pending an explicit policy. No zero filling or imputation.
3. For each scenario Ada issues one common development receipt to both
   models. Verify the exact case roster, ordered fold memberships, seed,
   policy and live training-only transformation. Under the current proposal
   the (117, 131) and (125, 131) examples leave (93, 104) and (100, 104)
   development cases, respectively. Each validation fold must retain at least
   20 per class and each training complement both classes.
4. Once independently reviewed, bind each separate source and receipt in C.
   Require B's live payload verification and independent C reconstruction.
   Reject crossed sources, receipts, axes, labels and fitted states. Preserve
   the existing controls. No caller-selected trust anchors or receipt bypass.
5. Max verifies identical paired populations, exactly one validation prediction
   per development participant, model and seed, and deterministic replay.
   Sentinel independently replays the pinned candidate. A refusal pass alone
   cannot establish positive interoperability or formal acceptance.

## Verification and integration

```powershell
.\.venv\Scripts\python.exe -m pytest -q --tb=short --maxfail=3 BASIL/tests/test_brca_model_provenance.py BASIL/tests/test_brca_baselines.py BASIL/tests/test_brca_evaluation.py BASIL/tests/test_brca_model_integration.py
```

The standalone tests use only closed, deterministic unit controls generated by `synthetic_controls`. The source recipe fixes artificial IDs, labels, values, preprocessing and partitions. Generic multiclass controls exercise C1 only. The C2 and C3 path accepts only the supported binary order. Testing missing peer modules proves denial locally. It cannot demonstrate successful cross-track integration.

### Mandatory combined replay for Integration

Run inside a fresh temporary candidate with the pinned A, B and C source, no patient storage and `BASIL` on the import path. Missing modules must fail the combined job. The combined JUnit report must include the positive `test_synthetic_replay` as well as `test_dependency_boundary`. The mandatory calls are explicit.

```python
from pathlib import Path
from tests.test_brca_model_integration import fixture_inputs, hostile_replay, replay
from src.models.brca_bridge import verified_fold

directory = Path("BASIL/experiments/brca")
run, policy, summary = replay(directory)
rejected = hostile_replay(directory)
record = fixture_inputs(directory)[0]
fold = verified_fold(**record)
```

For independent mutation tests change one field of the returned synthetic record and require rejection at `verified_fold`. Change one derivative and require rejection at `validate_run`, `verify_summary` or `report_metadata`. The recipe makes 20 artificial rows from two A examples under distinct fake keys. It carries each complete measurement and label pair together. B reserves only a toy partition in an in-memory synthetic archive and reopens its development projection with the pinned receipt. Every synthetic case key maps to exactly one artificial participant and vice versa. The ordered mapping is bound into the evidence. Four toy folds, two seeds and repeated vectors verify software behavior only. They do not meet scientific support criteria.

### Decisions requiring investigator review

- [A?s statistical plan](https://github.com/AdamCankaya/PhDNeural/blob/e1a445f42ed0246ea965e7bee926694a20c88b25/BASIL/experiments/brca/STATISTICAL_ANALYSIS_PLAN.md) remains provisional. A must confirm retrospective timing, assay and label eligibility, pathology and permitted use. B must review the one-to-one case mapping and freeze the independent split and preprocessing policy.
- Confirm the population and estimand, class support, threshold, primary AUROC, conditional paired interval interpretation, precision, handling of undefined estimates and calibration disclosure limits. Repeated seeds share participants and are never pooled as independent evidence.
- Freeze training settings, tolerances, resources and environment. Do not tune or select models on the independent test set. Authorization, independent verification and disclosure review remain outstanding. H4 and M2 evidence covers C only. Research R1, R2 and R4 acceptance remains open.
