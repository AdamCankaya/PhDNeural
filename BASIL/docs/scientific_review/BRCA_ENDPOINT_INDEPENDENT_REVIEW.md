# What does a positive classification mean?

[Source key and revisions](README.md) · [R1 and R2](SCIENTIFIC_RISK_REGISTER.md)

## Define the target before the model

Estimate how well a score from a selected archived primary invasive breast carcinoma ranks a participant with recorded seventh-edition pN1–3 above one with recorded pN0, within the eligible TCGA-BRCA population. The reference is the original diagnosis's pathologic **regional** node category. The observation point is retrospective RNA readout. No prediction horizon is defined. Pathology can already be known then.

A positive label describes the historical classification. It cannot identify when dissemination occurred, distinguish every burden level, establish positivity in a particular axilla or predict a future event. This distinction matters even if the model sees only RNA. The baseline requirement in #492 needs an explicit supervisor interpretation before adoption. If the intended decision precedes staging, stop this design.

## Reference standard

The [AJCC 7 table](https://d2p5mjfnmszg5h.cloudfront.net/pamphlet/breast-cancer-staging_AJCC_7th.pdf) supports the following interpretation of the exact #519 mapping of diagnoses.ajcc_pathologic_n.

| Recorded category | Meaning for this contrast | Review judgment |
|---|---|---|
| N0 and N0 (i-) | Reference group, with different detail about assessment | Keep the original values for audit. An unspecified result cannot document a particular examination technique. |
| N0 (i+) | Isolated tumor cells within pN0 | Include in pN0. Calling the group entirely free of tumor cells would be wrong. |
| N0 (mol+) | Molecular evidence without histologic or immunohistochemical metastasis | Include in pN0. This is a nodal reference finding, distinct from the primary tumor RNA predictors. |
| N1mi | Micrometastasis, beyond isolated-cell criteria and no deposit above 2 mm | Include in pN1–3. The question includes microscopic disease. |
| Listed N1, N2, N3 and their listed suffixes | Regional disease with heterogeneous sites and burden | Keep positive, with no inference that all positives are macrometastatic. |
| NX, absent, conflicting, clinical, explicitly post-treatment or unlisted codes | Reference unavailable or outside the definition | Exclude with reason. Even an edition-recognized variant outside the whitelist needs review. Never infer from T, M, overall stage or therapy. |

Use recorded codes. Do not reconstruct deposit sizes or reinterpret pathology from expression. Require specialist review of how source abstraction handles edition, specimen linkage, nodal evaluation, isolated cells, ambiguous suffixes and possible loss of treatment prefixes. An exact match is a coding check. It cannot adjudicate undocumented procedures.

## Why test this association?

Primary-tumor programs affecting invasion and the surrounding immune or stromal mixture could correlate with nodal involvement. Tumor size, subtype, time to ascertainment, treatment and nodal sampling could produce similar associations. A classifier cannot separate these mechanisms by discrimination alone.

Evidence is mixed and weak signal is plausible. The subtype study (S3) did not identify a differential signature. Dalton and Rakha (S4) found limited discrimination across three cohorts using different algorithms. Neither rules out multivariate signal here. Dihge and Li (S5) include clinical variables, and axillary findings need not cover every regional category. Differences in ascertainment, edition, assay, eligibility and possible TCGA overlap preclude importing a target AUROC or treating those reports as independent validation.

## Dissertation fit

A single, balanced anatomic contrast provides a credible test of a reproducible evaluation pipeline under weak signal. Retain it provisionally over the [other candidates](BRCA_ALTERNATIVE_DESIGNS.md). A valid weak or null result is informative about this task. Low discrimination across all models could leave little information for comparing biological priors. It would give little basis for rejecting pathway knowledge generally. Paper 1 needs a separate matched experiment and an explicit uncertainty budget. See the [decision package](SUPERVISOR_DECISION_PACKAGE.md).
