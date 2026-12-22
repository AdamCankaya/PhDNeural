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


## What the current Atlas revision establishes

[The v1.0.0 card](https://github.com/AdamCankaya/PhDNeural/blob/9cce3e6dd25daee856235e51484beb0041553807/BASIL/experiments/brca/endpoint.md#L13-L23) conditions on an archived, qualifying primary specimen. Its logical assessment event is when the stored expression vector is read. The recorded index pathology is the reference even when workup was completed at another time. The endpoint is **recorded regional pN category**, with no future horizon. N0(i+) can contain isolated cells. N0(mol+) can include molecular evidence. N1mi remains positive even though the contrast then combines microscopic disease with greater nodal burden. An alternative focused on macrometastasis would require a separately justified and ascertainable outcome. Dropping N1mi alone would not prove that outcome.

The [Atlas tests](https://github.com/AdamCankaya/PhDNeural/blob/9cce3e6dd25daee856235e51484beb0041553807/BASIL/tests/test_brca_endpoint.py#L15-L29) sample positive suffixes. [Independent checks](verify_atlas.py) exercise all 16 admitted literals, the declared edition, unsupported suffixes and spelling variants, explicit clinical and post-treatment strings, conflicting and absent values, class direction and feature exclusions. For example, a bare code such as N1mi survives while ypN1 is rejected. A stripped prefix can still leave an accepted bare code. Correct lookup under [the schema](https://github.com/AdamCankaya/PhDNeural/blob/9cce3e6dd25daee856235e51484beb0041553807/BASIL/experiments/brca/endpoint.schema.json#L143-L165) cannot recover that history or validate nodal examination quality.

Before accepting R1–R2, a qualified breast pathologist or clinical reviewer must reconcile the registry field with the intended regional definition, laterality and index diagnosis, minimum evidence of nodal assessment, sampling intensity, original versus treated pathology, and loss of prefixes or ambiguous suffixes. Record a rule for each uncertainty (retain with an explicit limitation, exclude and recalculate, or stop). Unsupported strings including N0 (mol-) stay excluded under this exact whitelist. An amended mapping needs a new signed version and support audit. No silent normalization.
