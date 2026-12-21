# TCGA-BRCA endpoint card v0.1 (2026-12-21)

## Decision

**Blocked pending a reproducible metadata audit; no endpoint is approved for model fitting.** The leading candidate is ordinal overall pathologic stage from `diagnoses.ajcc_pathologic_stage`, not T category. Current evidence establishes a useful candidate but does not establish case-level overlap with a permitted baseline assay, diagnosis/stage completeness and agreement, staging edition consistency, class counts after deterministic specimen selection, or credible temporal availability of the proposed RNA assay. These are gating facts, not values to impute.

## Population and task under evaluation

- Population: people in GDC project TCGA-BRCA with a primary breast invasive carcinoma diagnosis; current GDC project documentation reports 1,098 cases. This project total is not an eligible-cohort count.
- Proposed instant: a primary tumor specimen collected at or before the clinical staging assessment. Because RNA sequencing on archived specimens is not demonstrated to precede staging, this is currently a contemporaneous tumor characterization task, not prospective prognosis, screening, or treatment selection.
- Proposed assay: one open STAR gene-expression quantification file per person, primary tumor sample type 01. Confirm workflow, units, file access, specimen links, and assay timing before inclusion.
- Candidate target: ordered overall `ajcc_pathologic_stage`, normalized only by a frozen explicit mapping after inspecting all observed values and `ajcc_staging_system_edition`. Do not silently merge substages or editions. Do not substitute `ajcc_pathologic_tumor_stage` (T category) for overall stage.
- Estimand: patient-level out-of-fold ordinal prediction error, with macro one-vs-rest AUROC and per-class recall as secondary views only if class support permits. Prespecify ordinal absolute stage distance as primary, but freeze the precise stage mapping and metric implementation only after the audit confirms a coherent common ordering. If it does not, block rather than force a binary grouping.
- Decision rule: no clinical deployment threshold. This is exploratory development-only research. Any class decision uses maximum predicted probability; report class order and confusion matrix.
- Independent test: reserve once by patient after endpoint and feasibility are frozen; do not use it to pick endpoint, mapping, features, or hyperparameters.

## Evidence and alternatives

GDC Portal documentation reports 1,098 TCGA-BRCA cases and clinical and biospecimen records for the project; the current API guide supports querying nested case and biospecimen fields. These totals do not prove assay-label intersection. GDC fields include `diagnoses.ajcc_pathologic_stage` and `diagnoses.ajcc_staging_system_edition`; the dictionary and actual returned records must be reconciled during A1/A2. References: [GDC project portal](https://portal.gdc.cancer.gov/projects/TCGA-BRCA), [GDC search/retrieval API](https://docs.gdc.cancer.gov/API/Users_Guide/Search_and_Retrieval/), [available fields](https://docs.gdc.cancer.gov/API/Users_Guide/Appendix_A_Available_Fields/).

Alternatives considered: (1) future survival/recurrence is not suitable for the April classifier preview without a defined horizon, censoring analysis, event adjudication, and time-to-event methods; (2) binary stage grouping would discard ordinal information and is unsupported until counts and clinical rationale are reviewed; (3) receptor subtype is a separate endpoint requiring a frozen definition and assay-independent label audit; (4) T category is not overall stage. No model scores were used to select the candidate.

## Exclusions and feature policy

No case-level exclusions have been computed yet. The only verified aggregate is project total 1,098. The audit must enumerate disjoint counts for non-primary/missing specimen, absent or controlled assay, missing/ambiguous/conflicting stage, unsupported edition, duplicate aliquot resolution, and final one-person cohort. Until then, each count is **unknown**, not zero.

Allowlist (conditional): STAR gene-level expression values from the selected primary tumor aliquot, with gene IDs and units retained. No clinical variables are allowed in the initial assay-only model. Explicitly forbid stage fields, T/N/M categories, diagnosis text, treatment, receptor status if it defines or closely encodes target, outcomes, vital status, follow-up, survival, and any post-index specimen/measurement. Fit filtering/imputation/scaling inside each training fold only.

## Precision worksheet and proceed criteria

Target: 95% interval half-width no greater than 0.10 for each reported class recall and no fewer than 20 validation patients per class across pooled out-of-fold predictions. At 20 observations, the worst-case binomial normal-approximation half-width is 0.219; exact/paired-bootstrap intervals can be wider. Thus this minimum is a floor, not proof the target is met. Compute Wilson intervals for class recall and participant-level paired bootstrap intervals for model comparisons after counts are known. With 5 folds, estimate pooled validation support as approximately 0.8 times each eligible class count; require at least 25 eligible patients per class for the 20-validation floor, then reduce folds deterministically if a fold is infeasible. Do not merge classes based on model performance. If support is insufficient, block classification claims and seek domain-reviewed, pre-performance grouping or a different endpoint.

Proceed only when A1 records query/release/retrieval/checksums and open-only files; labels and assay join one-to-one at person level; stage mapping/edition and timing pass review; every class meets the prespecified floor under grouped folds; assay-only allowlist passes leakage tests; and a reviewer approves the endpoint card. As of this version: **BLOCKED**.
