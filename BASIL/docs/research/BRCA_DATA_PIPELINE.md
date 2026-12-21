# BRCA data pipeline for the April 2027 preview

**B1–B3 engineering has been verified on artificial inputs.** Research acceptance remains open under [#492](https://github.com/AdamCankaya/PhDNeural/issues/492). No clinical performance estimate, research split or fitted research artifact is supplied. The provisional [A2 v1.0.0 card](https://github.com/AdamCankaya/PhDNeural/blob/2ba8906febb0c2f9b63e561f09a570405706beca/BASIL/experiments/brca/endpoint.md) supersedes the earlier overall-stage candidate.

## Responsibilities and handoffs

| Boundary | Responsibility | Evidence |
| --- | --- | --- |
| A1 and A2 | Access, provenance, case and aliquot linkage, assay verification, eligibility and scientific freeze | A's reviewed snapshot, endpoint schema, exclusion ledger and precision worksheet are required for research |
| B1 · R1 | `src/data/adapters/brca/research_loader.py` and `validation.py` validate normalized inputs and report separate patient and assay flows. `provisional.py` checks the synthetic A2 interface. | `test_brca_loader.py`, `test_brca_loader_provisional.py` and [input contract](BRCA_DATA_CONTRACT.md) |
| B2 · R1 and R2 | `src/data/splitting/brca.py` separates the reservation process from development replay. `private_archive.py` publishes immutable JSON. | `test_brca_splitting.py` checks row order, class support, overlap, replay and corruption |
| B3 · R1 and R2 | `src/data/preprocessing/brca.py` fits transformations on one development training partition and supplies the ordered fold | `test_brca_preprocessing.py` checks alignment, perturbations, private state and the C1 interface |
| C1 through C3 | Model fitting, participant-paired predictions and evaluation | [C 0.2.0 contract](https://github.com/AdamCankaya/PhDNeural/blob/cff302e62b123578f3abd0f65dd5a19693f445d3/BASIL/docs/research/BRCA_MODEL_CONTRACT.md) consumes `Fold(**state.payload(dev).as_kwargs())` |

### Run a synthetic fold

From the repository root use the project environment with `BASIL/docker/requirements.txt` and pytest. This PowerShell example creates temporary synthetic files only. Class names, sample counts, seed, fractions and transformation choices demonstrate the API.

```powershell
$env:PYTHONIOENCODING = "utf-8"
@'
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
sys.path.insert(0, "BASIL")
from tests.fixtures.brca_data.synthetic import synthetic
from src.data.adapters.brca.research_loader import load_cohort
from src.data.splitting.brca import SplitPolicy, reserve_once
from src.data.preprocessing.brca import Options, fit, restore

data, definition = synthetic((10, 10, 10))
cohort = load_cohort(data, definition, synthetic=True)
policy = SplitPolicy("synthetic-v1", seed=42, folds=4, test_fraction=0.2,
                     stratify=True, min_test=1, min_train=2, min_valid=1, min_pooled=4)
with TemporaryDirectory() as tmp:
    root = Path(tmp)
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
5. Run `reserve_once` only in the custodian process. A research request requires an explicit approval reference and the canonical directory below. This parameter records provenance. The integrating runner must independently verify the freeze and authorization. A model process receives only the restricted projection, never the source tables or reservation.

## Fold preprocessing and leakage controls

`fit` requires the exact training case keys in manifest order and extracts its own training rows. `transform(dev, "train")` and `transform(dev, "valid")` check membership, schema, training values, dimensions and finite inputs. No arbitrary matrix or test selector is accepted. Validation values are used only to transform validation rows. Scores and outcomes play no part in selecting features.

- An all-missing column raises by default. Explicit `drop` removes it. Filter other columns above `max_missing` using training rows alone. Missing retained values raise by default. Numeric mean or median imputation learns a training fill, and categorical imputation uses the training mode with lexical tie breaking.
- Encode categorical levels in sorted order. An unknown level raises unless `unknown="ignore"` explicitly requests all-zero indicators before scaling. An optional observed categorical batch column is removed from predictors. Subtract each training batch mean minus the overall training mean from numeric columns after imputation. Missing or unseen batches fail. This simple offset correction requires separate scientific justification and is disabled by default.
- Filter on population variance of the transformed training columns. Optional `top_k` ranks by descending variance with original position breaking ties. Requesting more columns than remain fails. Z-scoring uses training means and population standard deviations, replacing zero divisors with one. Optional row L2 normalization preserves zero vectors. Both operations default off.
- Store the input schema, options, category levels, offsets, selected indices, final axis, training keys and training-value fingerprint with each fitted state. Use identical payloads for both models. A different fold may have a different feature axis. Choosing transformations from validation performance requires a separate nested protocol.

The legacy HDF5 class remains a scaffold. Its clinical tensor now uses a four-column subset of normalized inputs and excludes survival and censoring fields. It rejects arbitrary time aliases and incompatible scaling statistics. Rebuild old five-column scalers. Raw GDC offsets cannot be interpreted as elapsed baseline intervals without explicit normalization. Do not route the assay-only preview through the legacy tensor or demo fallback paths.

## Private archive and recovery

The existing `BASIL/.gitignore` excludes `BASIL/data/`. Leave acquisition files, verification outputs, historical archives and readiness markers in place. For future reviewed runs, the canonical reservation directory is `BASIL/data/private/brca/v1/<snapshot-key>/`, where the key is `private_archive.digest(schema.snapshot_id)`. Keep that directory restricted to the data custodian. Git ignore rules do not confer access control.

| Path under the snapshot directory | Owner and contents |
| --- | --- |
| `source/` | Integrator records source references, release, acquisition UTC, checksums, normalized schema, mapping, eligibility version, verified gene axis and disjoint exclusions. Keep records private. |
| `reservation.json` | B2 custodian-only schema, policy, approval reference, exact source digest and all assignments. Never distribute to development. |
| `development.json` | B2 restricted schema, assignment map for development only, membership and feature hashes. Provision only this file and corresponding approved rows to an isolated development area. |
| `runs/<revision>/<endpoint>/<split>/<configuration>/fit-<fold>.json` | B3 private state and SHA-256 digest. Pass this versioned run directory to `save` and `restore`. |
| `runs/.../execution/` | Integrator records environment lock, hardware, threads, model seeds, fold hashes, timings, exit status and reviewer evidence. C owns model and evaluation artifacts. |

The custodian sends `dev.receipt` via a trusted private channel. Use `open_development(restricted_dir, schema, policy, development_rows, receipt=receipt)` where the loader process can read only the projection. The function verifies the exact roster, values, labels, axis and assignment before use. For research, the restricted directory must also be under the private versioned root. Enforce separation with operating-system permissions and separate processes. Hashes detect changes relative to the supplied receipt. They do not authenticate the sender.

Writes flush a sibling temporary file and publish with an atomic hard link. Use a filesystem supporting hard links. A byte-identical retry succeeds. A conflicting, damaged or stale file fails without replacement. If interrupted between reservation and projection, rerun preparation with exactly the same verified inputs, path, approval and policy. A missing projection can then be rebuilt. Never delete or overwrite an existing seal to obtain another split. Isolate conflicting artifacts for custodian review. `restore` refits on the verified training rows and checks byte equality of the JSON state, avoiding executable object loading. Record the environment for exact replay.

## Verification and remaining work

Run from the repository root in the worktree.

```powershell
.\.venv\Scripts\python.exe -m pytest -q --tb=short --maxfail=3
.\.venv\Scripts\python.exe -m compileall -q BASIL/src BASIL/scripts BASIL/tests
```

The B tests independently cover both class counts and ordered nonalphabetic names. The published synthetic A2 example and C integration replay provide cross-branch evidence. R1 still needs verified participant joins, a hand-checked eligibility ledger, allowable missingness, timing evidence, approved labels and the exact released expression axis. The provisional selection helper assumes prevalidated links. There is no GDC acquisition or clinical adjudication in B. The normalized loader deliberately requires explicit availability. An approved retrospective policy must handle missing procedure and receipt offsets upstream without inventing dates.

Before R2, freeze the split seed, fold count, input units and any preprocessing policy, including treatment of low expression, normalization and potential site or batch effects. Review institutional permissions and pathology assumptions. The integrator must bind the verified A1/A2 snapshot and manifest to the runner, confirm the registry and entry points, restrict access, lock dependencies and record resource use. C must validate the exact endpoint specification, ordered model outputs and paired evaluation. Require independent reproduction on the approved cohort before claiming either research criterion.
