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

## BRCA B1 and B2 synthetic acceptance

Ada 02 · Base `717af58` · Related issues #492 and #520 · Synthetic engineering only

The merged #522 and #570 behavior remains the baseline. The tests below exercise artificial inputs, in-memory derivatives and explicit denials. Passing them cannot establish acquisition authenticity, research eligibility or scientific acceptance. No new A2 or C contract is issued.

### B1 coverage

Test references are under `BASIL/tests/test_brca_`. Each row names a module suffix and a representative test without the `test_` prefix.

| Requirement | Evidence | Expected behavior |
| --- | --- | --- |
| Participant, case, specimen and aliquot cardinality | loader · identity_cardinality_and_modes, loader_acceptance · malformed_tables_and_many_to_many_join | Reject missing, duplicate or contradictory identities, malformed axes and many-to-many joins before output. |
| Multiple samples, ordering and lineage | loader · explicit_selection_and_flow, loader_acceptance · feature_map_order_preserves_axis_and_verified_lineage | Explicit synthetic selection, rejection on ambiguity. Shuffling rows and mapping keys preserves selected values, flow and source evidence. Reordering the declared feature axis fails. |
| Atlas eligible assay links | loader_provisional · eligible_order_and_ambiguous_link, loader_policy · selector_requires_ordered_links, a2_uuid_selection_disagrees_with_earliest_specimen | R12 pairs the lowest sample UUID with the later eligible specimen. Both input orders choose it, while the dated fixture chooses the earlier specimen. Require ordered canonical sample, aliquot and file UUID triples from one case. Resolve the minimum tuple without labels. The helper does not certify eligibility. |
| Missing, extra or forbidden columns and types | loader · leakage_and_dimensions, loader_readiness · hidden_target_in_an_allowed_feature_fails_source_replay, loader_acceptance · unserializable_and_nonfinite_measurements | Preserve declared missing values. Reject schema drift, concealed target substitutions, invalid types and nonfinite values with a value-free input error. |
| Policy and labels | loader_acceptance · malformed_policy_is_rejected_as_input_error, loader · unknown_and_missing_endpoint, loader_readiness · pinned_a2_contract_requires_review_on_change | Reject malformed policies, unknown mappings and endpoint drift. Keep exclusion decisions explicit. |
| Temporal consistency | loader · dates_and_time_axis, loader_integrity · m1_timing_rules_and_research_denial, loader_combined · verified_archived_timing_replay | Dated inputs retain unit, order and availability checks. Archived characterization preserves unavailable offsets and treatment uncertainty. Never substitute receipt for collection or infer prospective availability. |
| Provenance, receipts and research isolation | loader_integrity · h1_record_measurement_and_label_substitutions, h2_reverse_contamination_and_cache, h4_replay_rejects_missing_lineage_and_mutations | Require the verified fixture parent or regenerated B source. Reject altered records, relabelled fixtures, crossed origins and missing evidence. No research reader or protected cache. |

The pinned Atlas v1 proposal uses AJCC 7th edition pathologic N, ordered classes `pN0`, `pN1-3`, and only `tpm_unstranded` on the verified versioned gene axis. Neither clinical fields nor future information may become predictors. The full planning document must match the reviewed endpoint digest. The exact legacy eight-field stub still supports count arithmetic alone. It cannot project data or authorize a split.

### B2 coverage

| Requirement | Evidence | Expected behavior |
| --- | --- | --- |
| One assignment per participant | splitting_readiness · case_conflicts_duplicates_and_repeated_observations, splitting_acceptance · grouping_rejects_duplicate_specimen_or_aliquot_across_people | Enforce a participant to case bijection. Group distinct observations for counting, reject conflicting labels and duplicate assay identities, and require one selected observation before reservation. |
| Determinism and changes | splitting_readiness · replay_is_invariant_to_full_input_shuffle_and_seed_sensitive, changed_parent_ids_labels_and_values_are_rejected | Same source and seed replay the same assignment under permutation. Seed, eligibility, policy and source identity remain bound to the derivative. |
| Explicit support and policy | loader_policy · planner_rejects_same_version_drift, splitting_acceptance · named_policy_unequal_support_and_exact_ceiling, reservation_rejects_manually_lowered_feasible_fold_count, binary_proposal_rejects_multiclass_even_with_support | Check the binary rule again on grouped counts. Reject stale K, a lower feasible K and wrong class cardinality. Never silently adapt a supplied policy. |
| Development folds and seal | splitting_readiness · fold_overlap_support_and_holdout_denial, splitting · research_gate, independent_development_replay_requires_exact_projection | Disjoint participant sets, one validation turn per development participant, no test fold access, fabricated approvals or substituted receipts. Only an ephemeral synthetic archive. |
| Preprocessing boundary | preprocessing_readiness · changed_sealed_or_validation_source_never_changes_training, each_fold_replays_only_its_own_state | Train within each fold. Validation and sealed perturbations cannot change fitted statistics or selected features. Reject cross-fold state. |

#### Decision fixtures, not a policy selection

For `a2-proposed-1` only, compute the proposed ceiling of 20% separately per class. The smaller remaining class must meet the pooled floor of 93 and supply 20 per validation fold with both classes present in training. Evaluate 5, 4, 3, 2 in that order before fitting. For feasible rows, the fabricated larger class contains 131 and leaves 104. Rejection at 116 uses a different sufficient majority size.

| Smaller class | Proposed exclusion from development | Remaining | Count-only outcome |
| ---: | ---: | ---: | --- |
| 116 | 24 | 92 | Block |
| 117 | 24 | 93 | 4 folds |
| 124 | 25 | 99 | 4 folds |
| 125 | 25 | 100 | 5 folds |

Three and two folds are unreachable under these simultaneous floors because 93 already supports four. Changing the precision target, floors, candidate order, allocation or fallback requires a new reviewed version. Generic synthetic split policies remain separate. Count arithmetic cannot identify a roster. Verified parent and membership evidence bind the actual synthetic derivative.

### Handoff and reproduction

Run from the repository root in PowerShell with the project environment.

```powershell
$tests = (Get-ChildItem BASIL/tests/test_brca*.py | Where-Object { $_.Name -match '^test_brca_(loader|splitting|preprocessing)' }).FullName
.venv\Scripts\python.exe -m pytest -q --tb=short --maxfail=3 @tests
.venv\Scripts\python.exe -m pytest -q --tb=short --maxfail=3
.venv\Scripts\python.exe -m compileall -q BASIL/src BASIL/scripts BASIL/tests
```

The [B-to-C contract](BRCA_DATA_CONTRACT.md) remains at 1.0.0. Max retains the eight-input verifier and the reviewed 20-row C fixture. Generic B stress cohorts and the counts above are outside that bridge. Sentinel should replay the unchanged fixture on the exact candidate revision and verify rejection of changed parents and receipts. Review evidence belongs to that revision only.

### Activation checklist after approval

All items remain open for research. Stop on any mismatch or missing evidence.

1. Atlas and the investigator must close A1 with trusted source, authorization, snapshot, checksums, parent links and reconciliation. Require a verified acquisition service and record-level membership.
2. Freeze A2 after qualified clinical and scientific review. Pin the endpoint digest, exclusions, timing uncertainty, treatment handling, label mapping, gene order and eligibility policy. Obtain human approval for the analysis and split policy including support, seed, precision and infeasibility rules.
3. Sentinel must independently demonstrate lifecycle and storage isolation, runtime identity, access and release controls, negative tests and required CI enforcement. Obtain explicit permission for the exact protected operation before accessing data.
4. In a separately reviewed implementation, enforce the trusted service and approved versions, rebuild eligibility and reconcile source totals. Freeze the roster digest. Independently verify counts and feasibility before any reservation. A failed check goes back to review.
5. Only with explicit reservation authority, seal once under the approved custodian, bind the assignment receipt, verify zero overlap and expose development membership alone. Require a separate training authorization before fitting fold-specific transformations.
6. Max and Sentinel must independently replay the authorized development handoff. Preserve the sealed test boundary until a separate investigator-approved evaluation and release decision. No step here enables research through a flag, approval string or synthetic receipt.
