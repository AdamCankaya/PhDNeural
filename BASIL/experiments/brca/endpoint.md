# TCGA-BRCA endpoint card · v1.0.0 · 21 December 2026

**CONDITIONAL GO for feasibility. Research training remains blocked.** The investigator selected contemporaneous AJCC 7th-edition regional nodal status for review. This replaces the provisional overall-stage candidate from [v0.1](https://github.com/AdamCankaya/PhDNeural/blob/21e79d29184f12a155ef610e5b8a0ea7cfd2e643/BASIL/experiments/brca/endpoint.md). No predictive model or score informed selection.

[Machine-readable specification](endpoint.schema.json) · [JSON Schema](endpoint.validation.schema.json) · [Synthetic example](synthetic.json) · [Precision worksheet](precision_worksheet.json)

[Verified inventory](../../docs/data/brca_inventory.md) · [Endpoint comparison](feasibility.md) · [Handoff and authorization](handoff.md) · [Mandatory source and fixture provenance](provenance.json)

**SYNTHETIC · DEVELOPMENT ONLY · INELIGIBLE FOR SCIENTIFIC EVIDENCE** applies to the example and all its derivatives.

## Question and population

At availability of archived primary tumor expression, how well can each model distinguish recorded pN0 from pN1–3 at the index invasive breast cancer diagnosis? This retrospective classification has no future horizon. It supports no claims about screening, prognosis, preoperative prediction, clinical utility or replacement of nodal examination.

Use one TCGA-BRCA case UUID per complete participant barcode. Require exactly one primary disease diagnosis classified primary, breast origin, invasive morphology ending /3, diagnosis index at day zero, prior treatment recorded No and edition 7th. Use the original primary pathology only. Exclude missing, conflicting or unsupported labels and editions. Reject recorded pre-index therapy, treatment preceding known procurement and invalid or reversed specimen dates. Missing receipt, procurement or treatment-start dates remain uncertain for this archival question only. Same-day ties cannot establish event order. Do not substitute processing-center receipt for procurement, infer untreated tissue or select another sample to rescue eligibility. The [GDC definitions](https://github.com/NCI-GDC/gdcdictionary/blob/develop/src/gdcdictionary/schemas/_terms.yaml) distinguish center receipt from the procedure producing the tissue. The prior-treatment flag cannot establish exact sequencing of surgery, staging and assay.

Require an open released RNA-Seq STAR - Counts TSV, aliquot linked by UUID within case, primary tumor code 01, Tumor and Primary descriptors, OCT or Unknown preservation. Exclude FFPE to reduce preservation differences. Check unknown preservation in sensitivity analysis. Select the lowest (sample UUID, aliquot UUID, file UUID) in canonical string order before reading outcomes. Reject ambiguous joins. A failed file blocks the run. Allow only finite nonnegative GENCODE v36 gene-level tpm_unstranded values in verified order. Fit transformations only on training folds. Exclude all clinical, diagnostic, treatment, timing, site, assay metadata and identifiers from features.

## Label and rationale

Use diagnoses.ajcc_pathologic_n in the [specified mapping](endpoint.schema.json). The ordered probability columns are **pN0, pN1-3**. pN0 includes N0 (i-), N0 (i+) and N0 (mol+). pN1-3 includes N1mi and listed N1–3 subcategories. Isolated tumor cells and micrometastases have distinct classifications in the [AJCC 7th edition](https://d2p5mjfnmszg5h.cloudfront.net/pamphlet/breast-cancer-staging_AJCC_7th.pdf) and [NCI staging tables](https://www.cancer.gov/types/breast/hp/breast-treatment-pdq). NX is unknown. Never infer N from overall stage, T, M or therapy. The endpoint is any recorded pN1–3 involvement, including micrometastatic disease. Confirm conventions with a pathology reviewer.

The historical owner audit reported 401 matches at 31 sites, 192 pN0 and 209 pN1-3. The owner reported passing file and gene checks. Independent reconciliation of original records and both exclusion orders remains pending (R8). See the [acceptance checklist and decision options](A2_READINESS.md). Eligibility remains provisional pending scientific review. Overall pathologic stage I–IV lacks stage IV support even before assay filtering. Pooling staging editions needs separate harmonization. Future survival needs censoring-aware design and new scope.

## Proposed analysis lock

The proposed policy would reserve ceil(20% of each class) by participant once after approval. No reservation has been made. Under the historical planning assumptions, reserving 81 would leave 320 development participants with 153 negatives and 167 positives. Only after a documented policy decision, use the largest feasible K from 5, 4, 3, 2 with at least 20 per class in every validation fold and both classes in training. Require 93 per class in pooled development for a worst-case Wilson 95% recall half-width ≤0.10. Stop if infeasible. Never tune against the independent test.

For each fixed seed, report pooled development out-of-fold AUROC for each model and the paired MLP minus elastic net difference. Higher is better. Never use outer scores for selection. Before fitting, decide whether to add the descriptive same-fit diagnostic in the [analysis plan](STATISTICAL_ANALYSIS_PLAN.md), weighting within-fold AUROCs by positive–negative pair counts. Flag a sign change or tie without inferring superiority. Call pN1-3 at probability ≥0.50. Report average precision with prevalence reference, sensitivity, specificity, positive predictive value, balanced accuracy, Brier score, calibration where supported, count and row-normalized confusion matrices. Report MLP minus elastic net, with lower Brier score preferable. Use 2,000 paired participant bootstrap draws (seed 492) per seed, percentile 95% intervals conditional on fitted models. Keep both predictions together. Omit undefined draws per metric, disclose counts and suppress intervals below 1,900 valid draws. Show fold and seed variation separately. Intervals omit training and model-selection uncertainty.

## Decisions still required

Use the [scientific review and decision table](A2_SCIENTIFIC_REVIEW.md), [statistical analysis plan](STATISTICAL_ANALYSIS_PLAN.md) and [institutional review checklist](../../docs/data/brca_institutional_review.md). The [A1 report](../../docs/data/brca_A1_acceptance.md) distinguishes local evidence from independent acceptance.

Review site, workflow and preservation sensitivity. Obtain pathology review of N categories, primary timing and treatment ascertainment, confirm institutional use and disclosure requirements, then freeze the endpoint and split with B and C. Require independent P0 isolation, trusted provenance and authorization for the exact run. Changes require a versioned amendment and a fresh run. Use synthetic fixtures only for engineering while blocked.
