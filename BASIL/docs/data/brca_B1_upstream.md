# A-to-B research-loader contract readiness

**Status: engineering reference, 28 December 2026.** This document describes public code and approved synthetic contracts at main `717af58fa2c43d03a6e8129c94346f6261687b8e`. It does not approve clinical definitions, access, research execution, partitions, or release. No source records or patient counts were processed for this assessment.

## Scope and readiness

The current B loader at `src/data/adapters/brca/research_loader.py` accepts a strict, normalized envelope and is fail-closed. `read_snapshot` always raises. `load_cohort` requires `synthetic=True`; normalized rows must independently reconstruct from the fabricated recipe in `development_fixtures.py`, and policy, measurements, labels and provenance must match. This is useful interface evidence for engineering only. It cannot ingest the archived GDC snapshot or create a research cohort. Its `Flow` counts describe only the synthetic input supplied to that call.

The A2 bridge in `provisional.py` separately validates the v1.0.0 endpoint contract and its synthetic fixture. It rejects research training and asks for a distinct seventh-edition staging definition. The archived projection also consumes this fixture and timing scenarios. Versioning and compatibility checks do not establish that the provisional question is clinically approved or that archival RNA was available before pathology.

## Normalized B1 envelope

| Input | Definition, source and type | Missingness / validity | Timing and role |
|---|---|---|---|
| `recipe` | Fabricated generator parameters; ordered recipe sequence | Required; exact synthetic generator must reproduce all bytes modulo documented row ordering | Test provenance only |
| `warning` | Permanent synthetic warning, string | Required by closed-record comparison; preserve verbatim | Test provenance only |
| `schema_version` | Literal `brca-input/1`, string | Required exact match | Interface version |
| `snapshot_id` | Synthetic parent snapshot identifier, string | Required and bound by independently rebuilt provenance | Not a GDC release or archive identity |
| `is_synthetic` | Boolean literal `true` | Required; every row must match. Mixed mode rejects | Research path remains disabled |
| `time_unit` | Policy-selected `days` or `iso_date`, string | Required exact match. No inferred conversion | Synthetic index clock |
| `clinical` | Nonempty ordered array | Required | One row per artificial case |
| `assays` | Nonempty ordered array | Required | Artificial linked assays |

The top-level object permits exactly `recipe`, `warning`, `schema_version`, `snapshot_id`, `is_synthetic`, `time_unit`, `clinical`, and `assays`. Unknown or missing keys fail validation.

## Row inputs

| Field | Source definition and type | Missing / validation rule | Temporal and downstream role |
|---|---|---|---|
| `origin` | Reconstructed fixture provenance object | Required and content-bound. Caller-provided claims alone do not authenticate it | Parent / audit lineage only |
| `case_id` | Canonical case UUID string in source; normalized identifier | Required. Duplicate clinical cases, malformed identity, or conflicting mapping rejects | Grouping identity; never a feature |
| `participant_id` | TCGA submitter participant identifier crosswalked from case | Required. One participant ↔ one case; repeated participant or contradictory mapping rejects | Join/group audit only; B2 must group by participant after confirming one-to-one case relation |
| `index_time` | Normalized index-diagnosis anchor, integer days or valid ISO date string according to `time_unit` | Required, typed exactly; Booleans, floats, invalid dates and mixed units reject | Diagnosis index. Source semantics remain diagnosis, not receipt or procurement |
| `labels` | Object containing the exact policy endpoint key and a string value | Required. Missing/unsupported labels reject unless an explicitly versioned policy opts to exclude them. No unknown-to-class coercion | Target only, derived from seventh-edition `diagnoses.ajcc_pathologic_n` by exact map |
| `specimen_id` | Sample UUID string from sample ancestry | Required, canonical identifier. Duplicate across assays rejects | Provenance and selection only |
| `aliquot_id` | Aliquot UUID string linked below the sample | Required and unique; conflicting parent link rejects | Provenance and selection only |
| `collected` | Normalized specimen procurement/collection event on the declared clock, integer days or ISO date | Required by current normalized loader. A source missing value cannot be imputed; this loader therefore cannot represent archival missing procurement without a versioned nullable policy change | Must be no later than availability. Collection is not receipt and neither establishes clinical result availability |
| `available` | Assay readout availability event on same clock and unit | Required, valid instant. Earlier than collection rejects; later than index is excluded as future | Archived expression assessment only. Does not support pre-staging prediction |
| `descriptors` | Exact map of required specimen descriptors and string values | Required, no unknown fields. Exact-match policy; missing/unknown preservation needs explicit policy and review | Eligibility audit; never feature. Current example's strict required descriptor semantics must be reconciled with approved OCT/Unknown alternatives |
| `features` | Map of the exact ordered policy feature names to numeric/categorical values | Required exact allowlist, no extra fields. Null is representable and counted. Invalid type or non-finite numeric value rejects | Measurement only. Current provisional A2 permits `tpm_unstranded`, one nonnegative finite value per gene on verified axis |

The policy object is also part of the verified input: endpoint version and field, ordered two-class labels, exact label map, ordered feature schema and types, forbidden feature list, specimen descriptor constraints, selection (`earliest`, `latest`, or `unique`), time unit, and explicit unmatched/invalid-label behavior. A policy change is a versioned contract change, not a runtime override. The current normalized clinical row has no treatment history or prior-treatment field, so this layer cannot independently apply the treatment-timing eligibility screen.

## A2 fixture and archived timing projection

`endpoint.schema.json` declares v1.0.0, ordered classes `[pN0, pN1-3]`, exact AJCC seventh-edition `ajcc_pathologic_n` mapping, and `tpm_unstranded` allowlist. The validator schema pins every field. `synthetic.json` requires synthetic marker, endpoint version, ordered classes, unique versioned `feature_names`, and examples with participant, edition, nodal code, derived label and an equal-length TPM vector. Participant and gene names must be unique; both classes must occur. Missing/non-finite/negative TPM and contradictory labels reject.

`provisional.select_uuid` accepts pre-verified `(sample UUID, aliquot UUID, file UUID)` tuples, rejects duplicate file and aliquot-parent conflicts, and selects the lexicographic minimum before reading a label. This deterministic order has no temporal interpretation. In B1, `load_cohort` instead applies a caller-specified earliest/latest/unique policy to eligible assay times; this is not equivalent to A's UUID rule. B2 must consume the single A-selected specimen or resolve and version this policy explicitly. Never select by target or model outcome.

`retrospective.synthetic_decision` is synthetic replay, not a new clinical observation. It carries assessment identifier `archived_expression_readout`; timing scenarios are independently fabricated offsets. Procurement, receipt and treatment start may be unknown. Known receipt/treatment before a known procurement rejects. Missing dates remain missing and flagged. The function validates the supplied fixture against its rebuilt expected result, and `project_retrospective` accepts only the named archived assessment. Do not translate it into prospective timing.

## Source coverage and gaps for B1

| Normalized input family | Upstream source | Source meaning / missing policy | Availability limitation |
|---|---|---|---|
| Case and participant | GDC `/cases`: `case_id`/`id`, `submitter_id`, project | UUID + full TCGA participant barcode; exact one-to-one crosswalk required | Keys remain internal and excluded from model matrix |
| Diagnosis index and label | GDC `diagnoses[]`: `diagnosis_id`, primary-disease flag, classification, tissue origin, morphology, `days_to_diagnosis`, prior-treatment status, AJCC edition and pathologic N | One unambiguous invasive primary breast diagnosis; day zero; exact edition and label key; unknown/unmapped remains unlabeled | Clinical review must resolve N0 variants, N1mi, unknown and treatment semantics |
| Treatment | Diagnosis `treatments[].days_to_treatment_start`, prior-treatment flag | Preserve missing starts and ordered history; known conflicting pre-index/procurement starts excluded by the approved rule | `prior_treatment=No` does not prove no neoadjuvant or other preoperative intervention |
| Specimen | GDC `samples[]`: sample UUID/barcode, sample/tissue/tumor descriptors, preservation, procurement and collection offsets | Exact primary tumor ancestry, one vial, OCT or explicitly recorded Unknown if approved; FFPE excluded. Dates optional for archival characterization; never impute | Most clinical order is unavailable. Receipt is not surgery/pathology date |
| Aliquot and assay file | Nested portions/analytes/aliquots and GDC file: UUIDs, ancestry, open/released state, data type, strategy, format, workflow/version, size, MD5, SHA-256 receipt | Exact unique aliquot-to-sample and file-to-aliquot joins. Verify open STAR Counts TSV bytes and gene axis | Workflow, site and processing can confound. Retain audit fields outside predictors |
| Expression | STAR TSV `tpm_unstranded`, versioned ordered Ensembl IDs | Require matching header and axis, finite, nonnegative numbers; maintain measured missingness and fail on missing gene/axis corruption | Only candidate feature; transformations fitted inside development folds after participant split |
| Outcome/follow-up and covariates | Demographic and clinical records including vital status, death, last follow-up, age, receptors | Follow-up/death prohibited even for missingness or selection. Age/receptors out of v1 pending separately approved question | Do not use future fields or their missingness as predictors |

Source field names and units are defined in [`brca_dictionary.md`](brca_dictionary.md); the complete default-deny predictor register is [`brca_feature_register.md`](brca_feature_register.md). Loader readiness is **synthetic-interface ready only**. Release 46.0 archive acquisition, provenance replay, authorization and A1 independent review remain upstream blockers. Agent B must not enable `read_snapshot` or research mode from this document.

## B2 population and selection requirements

The clinical source's procedure offset may be missing under the archival definition, but normalized B1 currently requires a collection instant. B1 also drops treatment history and prior-treatment status from its row contract, so upstream eligibility must be validated and bound to provenance or added under a reviewed schema version. B must not substitute diagnosis, receipt or assay availability.



1. Freeze an outcome-blind eligibility predicate and specimen candidate ordering before class-derived analysis. Resolve whether the approved unit is case or participant. Confirm exact one-to-one crosswalk and make participant the indivisible split group.
2. Resolve sample selection contract parity: A's lexicographic sample/aliquot/file UUID first, versus B1's earliest/latest/unique event-time selection. A timestamp can be unknown and may be incomparable. Until approved, fail on ambiguity and do not invent a time or substitute receipt. Under the A2 proposal, select once before checking treatment and timing. If treatment started before procurement of the selected specimen, exclude the participant for timing conflict even when another specimen passes. Never substitute a later-ranked specimen.
3. Keep repeated assays under one participant and one split. B1 currently rejects globally repeated `specimen_id` and `aliquot_id`, even across cases; duplicate-file ancestry should be independently tested in the acquisition loader. Repeated eligible specimens under the same case are allowed only with a deterministic, outcome-blind choice; `unique` policy fails if multiple.
4. Derive labels once from a single approved index diagnosis. Duplicate participant/case links, multiple clinical rows per case, conflicting primary diagnoses, unsupported edition, NX or ambiguous nodal strings must reject or enter a documented exclusion reason. Do not map from overall stage.
5. Split participants before any learned imputation, filtering, scaling, ranking, selection or batch adjustment. Reconcile exclusions before partitions; any eligibility change requires new counts from the approved custodian, never from synthetic fixtures.

## Synthetic acceptance checklist

- [x] Exact schema, closed keys, provenance reconstruction and mixed-mode rejection are enforced in code.
- [x] Label map is pinned to AJCC 7th; missing, unknown, ambiguous, unsupported edition and inconsistent label fixtures reject in endpoint/provisional tests.
- [x] Duplicate participant and conflicting case identity, repeated clinical case, specimen/aliquot duplication and unmatched records reject in loader tests.
- [x] Future assay availability and collection-after-availability reject or exclude; invalid date type/unit rejects. Missing clinical procurement/treatment remains flagged in the archived timing projection.
- [x] Specimen eligibility is descriptor-gated and deterministic; outcome does not steer UUID selection in the A synthetic tests. B's separate event-time policy remains a contract ambiguity.
- [x] Feature allowlist is default-deny; `tpm_unstranded` shape, finite values, nonnegativity and ordered axis are tested.
- [ ] Approved clinical boundary for preservation Unknown, N0 variants, N1mi, therapies and specimen chronology.
- [ ] Independent protected-source roster reconciliation and first-exclusion-order replay (R8), under investigator/custodian authorization.
- [ ] B1 authorized snapshot reader, validated research authorization and source provenance integration. Synthetic readiness alone does not satisfy these.

## Decisions required

| Owner | Decision | Consequence while pending |
|---|---|---|
| Qualified pathology reviewer + investigator | Confirm exact AJCC 7th pN mapping, isolated tumor cells, N1mi and ambiguous/multiple diagnoses | Keep all labels provisional; no endpoint freeze |
| Investigator / clinical reviewer | Approve archived-expression retrospective scope and limits on timing and treatment claims | No prospective or clinical prediction wording |
| Investigator + custodian + institutional authority | Authorize access, protected replay, storage, retention and eligible reviewer | No real-data read, replay, partition or model training |
| Agent 04 + Agent 02, subject to human endpoint decision | Reconcile B1 specimen selection and nullable timestamp policy with A's outcome-blind contract | Loader remains synthetic only; ambiguity fails closed |
| Investigator + Agents 04/05/07 | Resolve exclusion flow, duplicate participants and both exclusion orders | Report only prior owner-reported aggregates as historical and conditional |

## References

- GDC [case dictionary](https://api.gdc.cancer.gov/v0/submission/_dictionary/case), [diagnosis dictionary](https://api.gdc.cancer.gov/v0/submission/_dictionary/diagnosis), [sample dictionary](https://api.gdc.cancer.gov/v0/submission/_dictionary/sample), [API field guide](https://docs.gdc.cancer.gov/API/Users_Guide/Appendix_A_Available_Fields/).
- Existing pinned local definitions at main `717af58fa2c43d03a6e8129c94346f6261687b8e`: `BASIL/docs/data/brca_dictionary.md`, `BASIL/experiments/brca/endpoint.schema.json`, `endpoint.validation.schema.json`, `synthetic.json`, `BASIL/src/data/adapters/brca/research_loader.py`, `provisional.py`, `retrospective.py`, and their tests.
