# BRCA data pipeline for the April 2027 preview

**SYNTHETIC · DEVELOPMENT ONLY · INELIGIBLE FOR SCIENTIFIC EVIDENCE**

**B1–B3 engineering has been verified on artificial inputs.** Research acceptance remains open under [#492](https://github.com/AdamCankaya/PhDNeural/issues/492). No clinical performance estimate, research split or fitted research artifact is supplied. The provisional [A2 v1.0.0 card](https://github.com/AdamCankaya/PhDNeural/blob/2ba8906febb0c2f9b63e561f09a570405706beca/BASIL/experiments/brca/endpoint.md) supersedes the earlier overall-stage candidate.

## Responsibilities and handoffs

| Boundary | Responsibility | Evidence |
| --- | --- | --- |
| A1 and A2 | Access, provenance, case and aliquot linkage, assay verification, eligibility and scientific freeze | A's reviewed snapshot, endpoint schema, exclusion ledger and precision worksheet are required for research |
| B1 · R1 | `src/data/adapters/brca/research_loader.py` and `validation.py` validate normalized inputs and report separate patient and assay flows. `provisional.py` checks the synthetic A2 interface. | `test_brca_loader.py`, `test_brca_loader_provisional.py` and [input contract](BRCA_DATA_CONTRACT.md) |
| B2 · R1 and R2 | `src/data/splitting/brca.py` separates the reservation process from development replay. `private_archive.py` retains live development state in memory only. | `test_brca_splitting.py` checks row order, class support, overlap, replay and corruption |
| B3 · R1 and R2 | `src/data/preprocessing/brca.py` fits transformations on one development training partition and supplies the ordered fold | `test_brca_preprocessing.py` checks alignment, perturbations, private state and the C1 interface |
| C1 through C3 | Model fitting, participant-paired predictions and evaluation | [C 1.0.0 verified fold](https://github.com/AdamCankaya/PhDNeural/blob/83e1271b6612c42460089a7cac431f11b32e23b5/BASIL/docs/research/BRCA_MODEL_CONTRACT.md) requires the complete A parent, B receipt and training state |

### Run a synthetic fold

From the repository root use the project environment with `BASIL/docker/requirements.txt` and pytest. This PowerShell example uses an in-memory synthetic archive. Class names, sample counts, seed, fractions and transformation choices demonstrate the API.

```powershell
$env:PYTHONIOENCODING = "utf-8"
@'
import sys


sys.path.insert(0, "BASIL")
from src.data.splitting.private_archive import SyntheticArchive
from tests.fixtures.brca_data.synthetic import synthetic
from src.data.adapters.brca.research_loader import load_cohort
from src.data.splitting.brca import SplitPolicy, reserve_once
from src.data.preprocessing.brca import Options, fit, restore

data, definition = synthetic((10, 10, 10))
cohort = load_cohort(data, definition, synthetic=True)
policy = SplitPolicy("synthetic-v1", seed=42, folds=4, test_fraction=0.2,
                     stratify=True, min_test=1, min_train=2, min_valid=1, min_pooled=4)
root = SyntheticArchive()

dev = reserve_once(cohort, policy, root)
options = Options(impute="median", all_missing="drop", standardize=True)
for i in range(policy.folds):
    train, valid = dev.partition(i)
    ids = tuple(row.case_id for row in train)
    state = fit(dev, i, options, train_participant_ids=ids)
    state.save(root)
    assert restore(root, dev, i, options) == state
    fold = state.payload(dev)
    assert fold.is_synthetic and len(fold.X_valid) == len(valid)
    assert not set(ids).intersection(fold.valid_participant_ids)
'@ | .\.venv\Scripts\python.exe -
```

For binary inputs call `synthetic()`. The fixture generator also takes explicit class counts for imbalance and infeasibility tests. The tests construct duplicate and unmatched records, repeated visits, missing columns, invalid dates, conflicting keys and forbidden fields by changing independent synthetic copies. Tests use no live service, model package from C or data from A.

## Partition procedure

1. Reconcile one case key per complete participant identity before selection. Repeated eligible observations remain in the same group. Resolve specimens under the approved rule before reservation. The estimation interface requires one row per participant and rejects unresolved repeats.
2. Set all `SplitPolicy` fields explicitly. The default proportional allocation rounds the overall test size up and assigns by greatest proportional shortfall subject to support constraints. Declared class order resolves ties. `ceil_per_class` rounds up within each class and requires stratification. With stratification off, use one group and still reject deficient partitions.
3. Order case keys within each stratum by SHA-256 of the canonical JSON pair [seed, case key], breaking ties by key. Reserve the first allocation and cycle the remainder over folds, carrying the starting offset across strata. Check minimum test, pooled development, training and validation counts **per class**. There is no retry with another seed or fold count.
4. For provisional A2 only, proposal generation uses 20% rounded up per class, at least 93 development participants per class and 20 validation participants per class per fold. It evaluates the supplied descending candidates 5 through 2 and reports a proposal. A reviewer must freeze the choice and seed. No actual cohort was partitioned.
5. Use `reserve_once` with a fresh `SyntheticArchive` for this synthetic exercise. The process receives only a development projection. Never copy the source or held-out roster into a model payload. No caller-supplied approval is accepted.

## Fold preprocessing and leakage controls

`fit` requires the exact training case keys in manifest order and extracts its own training rows. `transform(dev, "train")` and `transform(dev, "valid")` check membership, schema, training values, dimensions and finite inputs. No arbitrary matrix or test selector is accepted. Validation values are used only to transform validation rows. Scores and outcomes play no part in selecting features.

- An all-missing column raises by default. Explicit `drop` removes it. Filter other columns above `max_missing` using training rows alone. Missing retained values raise by default. Numeric mean or median imputation learns a training fill, and categorical imputation uses the training mode with lexical tie breaking.
- Encode categorical levels in sorted order. An unknown level raises unless `unknown="ignore"` explicitly requests all-zero indicators before scaling. An optional observed categorical batch column is removed from predictors. Subtract each training batch mean minus the overall training mean from numeric columns after imputation. Missing or unseen batches fail. This simple offset correction requires separate scientific justification and is disabled by default.
- Filter on population variance of the transformed training columns. Optional `top_k` ranks by descending variance with original position breaking ties. Requesting more columns than remain fails. Z-scoring uses training means and population standard deviations, replacing zero divisors with one. Optional row L2 normalization preserves zero vectors. Both operations default off.
- Store the input schema, options, category levels, offsets, selected indices, final axis, training keys and training-value fingerprint with each fitted state. Use identical payloads for both models. A different fold may have a different feature axis. Choosing transformations from validation performance requires a separate nested protocol.

The legacy HDF5 class remains a scaffold. Its clinical tensor now uses a four-column subset of normalized inputs and excludes survival and censoring fields. It rejects arbitrary time aliases and incompatible scaling statistics. Rebuild old five-column scalers. Raw GDC offsets cannot be interpreted as elapsed baseline intervals without explicit normalization. Do not route the assay-only preview through the legacy tensor or demo fallback paths.

### Batch and label controls for scientific review

A separate artificial label rotation holds validation membership fixed by using a label-independent synthetic assignment. Only validation labels and parent evidence should change. This control cannot substitute for the proposed stratified split. The named `a2-proposed-1` rule rejects proportional allocation and changed support parameters.

When every batch identifies its class, subtracting batch means can erase an entire class difference. The synthetic batch probe demonstrates this directly. Withhold any adjusted biological interpretation in that setting. Reject unseen batches. Before considering adjustment, review development-only class by site and batch support, overlap, missingness and assay comparability with Sage. No batch correction is selected for A2. Within-source performance cannot establish transfer to an unseen site or pre-staging availability.

## Isolation, recovery and migration

B 1.0.0 supersedes the private JSON publication and replay interfaces. Existing artifacts stay untouched. No path can authorize reading, writing, migration or promotion. The generic B generator uses a fresh `SyntheticArchive()` per synthetic run. Both synthetic-to-research and research-to-synthetic persistent transfers are denied because no artifact file operation is available. The only path-shaped argument still supported is C 1.0.0's temporary directory context for its pinned synthetic recipe. B checks the directory location and redirects, reconstructs the fixture independently and uses no artifact files there. The path provides no evidence.

Use `open_development(store, schema, policy, rows, receipt=dev.receipt)` with the same live archive. It checks the complete projection and returns a verified development object. For the C replay only, B can reproduce the exact synthetic assignment independently with A installed. Its legacy receipt is retained solely as an additional compatibility check after source verification. The full lineage binds the verified parents and membership separately. A matching receipt never authorizes a different assignment or origin.

`state.save(store)` retains a fitted fingerprint in memory. `restore(store, dev, fold_id, options)` reconstructs training statistics from the same verified partition and checks the fingerprint. A changed state, incompatible cache or missing parent fails. After process exit, rerun the approved artificial generator and rebuild everything. Never import earlier caches or pickle a model, transformation or partition as evidence.

Future research storage requires Integration-controlled operator identity, independent authorization for the exact run, separate identities and mounts, restricted source and output roots, private verification of A's complete acquisition replay and a protected integrity audit. Version source receipts, axis, exclusions, split and fit memberships, policy, environment, execution logs and evidence in that protected system. These are pending controls. B implements no research grant, persistence or release path.


## Synthetic readiness and review gates

The following checks supplement the original denial and integration suites. They do not establish research acceptance.

| Roadmap gate | Engineering evidence under `BASIL/tests/` | Remaining decision and owner |
| --- | --- | --- |
| B1 · R1 · 5 February 2027 | `test_brca_loader_readiness.py` denies altered identifiers, future availability, field or class changes, boolean clinical times and synthetic mode substitution. `test_brca_loader_combined.py` checks the A fixture parent and C replay. | Atlas must supply reviewed acquisition and eligibility evidence. The investigator and qualified reviewers must approve the A2 mapping, assay axis, timing and permissions. Sentinel verifies replay. |
| B2 · R1/R2 · 12 February | `test_brca_splitting_readiness.py` checks both input orders, fixed seeds, disjoint validation rosters, altered sealed parents, receipt types and infeasible support. | Sage reviews the proposed policy below. The investigator must freeze eligibility, support, seed and fold count. Sentinel must verify separated reservation and development access. |
| B3 · R1/R2 · 19 February | `test_brca_preprocessing_readiness.py` rebuilds independent synthetic parents, checks feature order and fitted statistics across perturbations, constant columns, array substitution and fresh per-fold replay. | Review transformations and missingness policy for the approved assay. Sentinel verifies runtime isolation, private storage and replay. Max checks paired predictions against the same verified memberships. |

### Proposed split review

For the [provisional endpoint](../../experiments/brca/endpoint.md) and [analysis plan](../../experiments/brca/STATISTICAL_ANALYSIS_PLAN.md), review `a2-proposed-1` with the A2 class order and case as the unit. Confirm the case-to-person bijection. Use the per-class ceiling rule and support floors above. With 125 fabricated participants per class, 100 remain per class for five validation folds. With 124, only 99 remain. A four-fold proposal then needs separate approval. A reservation configured for five must fail. Neither a proposal nor the example seed authorizes a reservation. Reject changed eligibility, source, endpoint or policy and obtain a new review before any replacement.

### Interpreting perturbations

The generator alone supplies the artificial source universe. The test changes either the complement of development or the current validation cases and reissues a complete source in a fresh in-memory archive. The snapshot and receipts must change. The ordered training roster, raw training hash, imputation, vocabulary, ranking, selected axis, centering, scaling and training matrix must agree. Validation features change only in the validation perturbation. State from one parent cannot be reused for the other. This checks functional isolation within the synthetic process. It cannot prove filesystem or container isolation.

## Verification and remaining work

Run from the repository root in the worktree.

```powershell
.\.venv\Scripts\python.exe -m pytest -q --tb=short --maxfail=3
.\.venv\Scripts\python.exe -m compileall -q BASIL/src BASIL/scripts BASIL/tests
```

On the isolated candidate with A, B and C present, run `tests.test_brca_loader_combined.verify_combined()` with BASIL on the import path, then the C integration replay. Require the positive and hostile tests, including `test_synthetic_replay`, without skips. Standalone B tests verify missing-service denial. They cannot establish cross-track acceptance.

R1 still needs protected source replay, clinical review of case selection, timing and labels, confirmed assay identity, institutional permissions and explicit approval. The M1 adapter exercises artificial A decisions only. Keep the signed-off scientific policy and actual patient data outside this development environment.

Before R2, freeze the split seed, fold count, input units and any preprocessing policy, including treatment of low expression, normalization and potential site or batch effects. Review institutional permissions and pathology assumptions. The integrator must bind the verified A1/A2 snapshot and manifest to the runner, confirm the registry and entry points, restrict access, lock dependencies and record resource use. C must validate the exact endpoint specification, ordered model outputs and paired evaluation. Require independent reproduction on the approved cohort before claiming either research criterion.
