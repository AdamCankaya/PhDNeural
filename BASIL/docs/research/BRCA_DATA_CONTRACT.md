# BRCA development data contract 1.0.0

**SYNTHETIC · DEVELOPMENT ONLY · INELIGIBLE FOR SCIENTIFIC EVIDENCE**

This P0 amendment supersedes B fold 0.1.0 and archive 0.2.0. B accepts two independently reproducible synthetic sources. Research ingestion, real reservations, fitted research objects, filesystem archives and release are disabled. A valid-looking checksum, authorization string, file, origin flag or manifest cannot enable them. No research permission can be inferred from CI or from this engineering contract.

## Fold payload

The verified `DevelopmentFold` carries a `lineage` field. Its `as_kwargs()` method returns a read-only argument view with the same lineage and the following named fields. A bare dictionary cannot establish provenance. Use C's typed bridge below. Each row represents one participant. Let n and m be the training and validation sizes and p the number of transformed features. All must be positive.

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

Use `development_fixtures.synthetic(counts, ...)` and `research_loader.load_cohort(data, policy, synthetic=True)` under `src.data.adapters.brca`. B replays the artificial recipe, verifies the exact tables modulo row order and checks the class mapping, units and ordered features before use. Unknown recipes, modified measurements or labels, stale origin records and contradictory modes fail. `read_snapshot` refuses every filesystem path. The schema below describes only this synthetic dated source.

| Object | Exact keys and meaning |
| --- | --- |
| Root | `schema_version="brca-input/1"`, nonempty `snapshot_id`, boolean `is_synthetic`, `time_unit`, `recipe`, permanent `warning`, nonempty arrays `clinical` and `assays` |
| Every row | Nonblank canonical strings `case_id` and `participant_id` in one-to-one correspondence. Literal `is_synthetic` must match the root and the explicit execution mode. Each `origin` binds data, measurement and label origins, source, snapshot and record checksum. |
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

### Identity boundary between loaders

The strict dated loader has exactly four observation identifiers. A case maps to one participant and the selected assay supplies one specimen and aliquot. The input contract excludes diagnosis and file fields. A source adapter must verify these links **before** normalization and retain their evidence upstream. Dropping extra columns from an untrusted record does not make it eligible. The separate archival replay preserves case, diagnosis, sample, aliquot and file in its projection. It has no entry to patient partitioning. Neither route can assert completeness of an external source inventory.

## A2 source and retrospective interfaces

[Agent A source binding 1.0.0](https://github.com/AdamCankaya/PhDNeural/blob/e1a445f42ed0246ea965e7bee926694a20c88b25/BASIL/experiments/brca/SOURCE_BINDING.md) defines the fixture, its companion, the shared endpoint digest and retrospective timing. The pinned specification uses SHA-256 over sorted ASCII-escaped UTF-8 JSON with Python default separators, finite numbers and one terminal LF. Never use the compact local partition hash in its place.

`synthetic_projection(spec, example, *, companion=..., parent=...)` requires A's installed validator, the pinned endpoint, complete policy and `verify_fixture_parent`, which rebuilds the measurement and label lineage using `verify_fixture`. Omit both optional arguments to reproduce the parent from A's pinned policy, or supply both for exact verification. Explicit nulls fail. The verified schema retains the original snapshot, warning, source and ordered record checksums. The two example vectors alone cannot establish clinical eligibility.

`src.data.adapters.brca.provisional` accepts the reviewed v1.0.0 **synthetic** example and supplied schema. `synthetic_projection` checks the edition, explicit mapping, ordered classes, unique participant keys, versioned ENSG names and nonnegative finite `tpm_unstranded` values. It returns a schema and tuples of (key, label, values). The example lacks verified dates and clinical joins, so this function cannot produce an eligible cohort. `select_uuid` takes preverified eligible (sample, aliquot, file) UUID triples from one case and returns the ascending minimum before outcomes are read. An unresolved link or failed selected assay must stop integration. `propose_split` takes explicit synthetic counts and seed, calculates the largest permitted feasible count under the supplied rule and returns a proposal only. Reservation always takes an explicit fold count.

### M1 archived characterization

Use `retrospective.synthetic_decision(scenario)` for the four single-specimen fixtures `missing`, `same_day`, `unknown` and `observed`, or the two synthetic pairs below. Pass `example_index=0` (default) or `example_index=1` to replay a complete verified artificial example with its own label and expression vector. These are independent scenarios, never additional observations for a cohort. Atlas selects by canonical UUID before screening treatment. B replays that decision against the complete candidate set, timing, source and assay. A different eligible file cannot inherit the selected expression vector.

| Scenario | Upstream selection | B outcome |
| --- | --- | --- |
| `multiple` | The lowest UUID belongs to the day 4 specimen. Receipt is on day 6 and treatment on day 9. | Preserve the day 4 specimen, verified label and ordered vector. Keep timing separate from predictors. |
| `timing_conflict` | The same specimen is selected. Treatment on day 3 precedes its procurement. | Retain the exclusion and selected IDs without a label or expression vector. Refuse projection even though the day 2 specimen passes on its own. |

On success, `project_retrospective(candidate, assessment="archived_expression_readout", synthetic=True)` returns `ArchivedProjection` with `case_id`, `diagnosis_id`, `sample_id`, `aliquot_id` and `file_id` from the verified A decision. `sample_id` identifies the specimen. The issued lineage operation is `archived-characterization/2` and remains unassigned. It cannot enter B2 or C. The strict dated loader remains separate. The endpoint and B-to-C versions are unchanged. No research approval follows from this replay.

### What the R12 replay binds

For the two paired scenarios B checks the complete declared case and two distinct sample, aliquot and file paths before accepting the upstream decision. The earlier unused assay remains in the input. A duplicate, missing link, conflicting case or reused descendant fails even if the selected tuple is unchanged. A raw ancestry check separately exercises Atlas’s `assay.link` with fabricated metadata. The B fixture starts from linked tuples and does not ingest a raw archive.

The selection parent is SHA-256 over the full canonical list in specimen order, including diagnosis, treatment offsets and specimen metadata. The replay checks it before and after A’s flow. A selected singleton has a different parent from a pair with the same winner. An eligible projection binds that parent, the exact decision fingerprint and the complete reconstructed candidate digest. The live issuance check also verifies object identity and content, including selected IDs and the vector. An exclusion cannot issue an observation.

These checks establish integrity relative to the pinned artificial generator and verified expression example. They cannot attest completeness of an independently supplied cohort, source authenticity or clinical eligibility. There is no trusted research candidate-set receipt. A production interface would require Atlas and Sentinel to agree on trusted enumeration, linked ancestry, assay membership and decision evidence before any implementation or protected use.

### B2 feasibility and authority

Arithmetic alone determines whether a proposed allocation can meet its stated support constraints. Under the provisional per-class ceiling of one fifth, at least 93 remaining participants per class and at least 20 per validation fold, the smaller class must start at 117 for four folds or 125 for five. Two or three folds cannot rescue the pooled floor. These are count checks with unrestricted participant groups. Site or batch restrictions could make an otherwise feasible design impossible.

The proposed ordering chooses the largest feasible candidate once, before fitting. The reservation guard checks the grouped roster and refuses a changed K. No statistical or clinical approval follows from those calculations. A research policy still requires a frozen eligible roster, approved estimand and precision rationale, stratification constraints, seed, failure rule, human sign-off and separate reservation authority. See the [synthetic boundary matrix](BRCA_DATA_PIPELINE.md#b2-coverage).

### R13 synthetic development receipts

The provisional A2 split can be tested on two additional **synthetic, development-only** sources. These are separate from the 20-row C control and the generic missing-value controls. No research data, clinical index or timing inference is involved.

| Scenario | Source counts in pN0, pN1-3 order | Development counts | Folds | Synthetic seed |
| --- | --- | --- | --- | --- |
| `k4` | 117, 131 | 93, 104 | 4 | 72 |
| `k5` | 125, 131 | 100, 104 | 5 | 72 |

The expected validation counts, independent of fold order, are three (23, 26) and one (24, 26) for k4, or one (20, 20) and four (20, 21) for k5. The within-fold cross-class pair totals are 2,418 and 2,080 respectively. These verify allocation only.

1. Atlas supplies `brca-r13-source/1.0.0` and `brca-r13-parent/1.0.0`. B rebuilds both through the dedicated A verifier and checks the source digest pinned to the requested scenario. An absent verifier, failed provider call, mismatched source or altered parent stops issuance with `ValueError`. There is no fallback.
2. B checks the endpoint digest, ordered classes, nodal mapping, unique versioned ENSG axis and complete finite nonnegative TPM. Each synthetic row has unique participant, case, diagnosis, specimen, aliquot and file IDs. The source record digest retains all six IDs. Measurement digests bind expression to the ordered axis and label digests bind edition, source category and class. B reconstructs the parent. The proposed, verified and reconstructed parents must all match the scenario-specific parent digest pinned separately from the source digest in [the synthetic contract from Atlas](https://github.com/AdamCankaya/PhDNeural/blob/4786950c2c733be3a25a036c689baca8ae374e5f/BASIL/experiments/brca/R13_SOURCE.md).
3. `src.data.splitting.r13.r13_development(scenario)` returns a live `Development` only. B uses `a2-proposed-1`, a fresh in-memory synthetic archive and the existing `brca-split/1` receipt machinery. The receipt binds origin, membership, assignments, split policy and feature values. It is deterministic within a scenario and cannot be transferred across scenarios. No caller-supplied rows, policy, seed or grant are accepted.
4. For each fold, use only the training cases for standardization. No missing assay values are permitted. The median imputation and all-missing drop exercised by generic B controls do not apply. B-to-C/1.0.0 continues to bind the fitted state and all four arrays to the development receipt.

```python
# From BASIL with the independently reviewed Atlas module present.
from src.data.preprocessing.brca import Options, fit, verify_payload
from src.data.splitting.r13 import r13_development

development = r13_development("k4")
train, valid = development.partition(0)
state = fit(development, 0, Options(standardize=True),
            train_participant_ids=tuple(row.case_id for row in train))
payload = state.payload(development)
verify_payload(development, development.receipt, state, payload)
```

Max must check a fresh reconstruction of the same scenario against the issued receipt, then verify the original live state, payload and arrays before independent transformation replay. The legacy C verifier continues to accept only its own receipt. Sentinel owns the combined candidate, verification and any integration pins.

Run `.venv\Scripts\python.exe -m pytest -q --tb=short --maxfail=3 BASIL/tests/test_brca_loader_identifiers.py BASIL/tests/test_brca_splitting_r13.py BASIL/tests/test_brca_splitting_r13_source.py` from the repository root. Without #603 the standalone run checks that missing and partial providers cannot issue either scenario. With the provider present the suite exercises parent substitution and all nine training-only folds. No test skips are permitted. Standalone refusal is insufficient for combined acceptance.

For an isolated combined replay, add only the reviewed source module from Atlas #603 at `4786950c2c733be3a25a036c689baca8ae374e5f` to the B candidate and **require** the provider in the test process. From a fresh PowerShell session run

```powershell
$env:BASIL_R13_REQUIRE_ATLAS = "1"
.venv\Scripts\python.exe -m pytest -q --tb=short --maxfail=3 BASIL/tests/test_brca_splitting_r13_source.py
```

Require four passes with zero skips in that process. Without Atlas this command must fail. The variable affects test expectations only and cannot enable issuance. Clinical eligibility, scientific policy, institutional authorization and separate execution and release decisions remain outstanding.

## Replay compatibility with C 1.1.0

C's synthetic extension continues to consume B-to-C/1.0.0. Keep all existing fields and their order. Pass the exact Python string receipt, typed split policy and issued payload. A NumPy scalar or array comparing equal to the receipt is invalid. Replay verifies the live evidence of each of the four arrays in feature and label order for train, then validation, and checks the ordered parent hashes against the receipt and fitted state. A detached array copy fails even when its bytes match. Rebuild the verified development projection and refit after process loss. No disk cache or serialized fold can restore trust.

A change to the A endpoint version, label map, class order, feature allowlist, provenance companion or authorization state requires explicit review of the pin and negative tests with 01, 03 and 04. Provisional fixture compatibility grants no permission to load a cohort.

## Verification at each boundary

- `b_provenance.Origin` binds the verified source identity, origin, snapshot, endpoint, ordered parent and source checksums, synthetic count, fallback status, purpose and permanent denials. `Lineage` binds origin to each split version, operation, row count and ordered parent fingerprints. The external A fixture digest and local B fingerprints have separate roles.
- `evidence_for(value)` checks a live issued object and its exact content. Independent array copies, replaced dataclasses, serialized dictionaries and missing or changed evidence have no standing. The interpreter must run only reviewed code. In-process identity checks do not protect against an operator with arbitrary interpreter access.
- `preprocessing.brca.verify_payload(development, receipt, fitted, payload)` checks live membership and typed evidence, refits on the exact training roster, regenerates arrays and compares the complete state and payload. The arrays have immutable backing and individually bound evidence. Copies must never serve as trusted inputs.
- C 1.0.0 consumes `src.models.brca_bridge.verified_fold(spec=..., companion=..., example=..., parent=..., development=..., receipt=..., fitted=..., payload=...)`. Preserve all eight arguments. C independently replays the pinned policy, fixture, typed assignment and fresh training-only fit. Only the reviewed 20-row artificial C recipe is supported by that bridge. The separate generic B generator does not qualify.

See [the pipeline guide](BRCA_DATA_PIPELINE.md) for a runnable example, private replay, limitations and the acceptance boundary.
