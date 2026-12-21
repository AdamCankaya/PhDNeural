# Can archived breast tumor expression distinguish recorded regional nodal status?

**BASIL v0.1 · Supervisor and pathology review · 21 December 2026**
**Conditional go for feasibility only. Endpoint v1.0.0 is provisional. All formal decisions are pending.**

[Endpoint card](endpoint.md) · [Exact mapping](endpoint.schema.json) · [Inventory](../../docs/data/brca_inventory.md) · [Statistical plan](STATISTICAL_ANALYSIS_PLAN.md) · [Investigator checklist](../../docs/data/brca_institutional_review.md)

## Decision requested

Accept or decline a retrospective comparison in people with invasive breast carcinoma whose primary tumor expression and AJCC seventh-edition pathological N category are available. At the point when the archived assay can be read, how well can an elastic net and a fixed multilayer perceptron distinguish the recorded **pN0 category from pN1–3**? The reference is pathology at the index diagnosis. There is no subsequent observation window.

The investigator selected this scope for review. The intended use is to compare two baseline procedures under the same patient sampling and information restrictions. The [dissertation preview](../../docs/plans/RESEARCH_PREVIEW_2027-04-30.md) needs a repeatable comparison before adaptive search. [Paper 1](../../papers/PAPER_1_BRCA.md) asks whether pathway structure improves prediction beyond matched sparsity. This preview establishes a possible cohort, reference outcome and controls for that later experiment. It cannot answer the pathway question or demonstrate clinical utility.

## Why the question changed

The planned first candidate was overall pathological stage. The [GDC diagnosis dictionary](https://api.gdc.cancer.gov/v0/submission/_dictionary/diagnosis) distinguishes `ajcc_pathologic_stage` from the T category. The audited schema did not support `ajcc_pathologic_tumor_stage`. The seventh-edition stage I–IV intersection had 402 people with inadequate stage IV representation. Pooling editions 6 and 7 raised the total to 830 and still left only 11 stage IV observations. Even two validation folds cannot each contain 20 stage IV observations. Merging metastatic disease into another category would change the clinical question.

Regional N supplies an anatomical distinction under a single edition, with sufficient measured class support for the proposed precision criterion. It narrows the scope and omits primary tumor extent and distant metastasis. The [candidate comparison](feasibility.md) was made before fitting or inspecting model scores. Do not interpret a pN0 label as early overall stage.

## Proposed reference standard

Read `diagnoses.ajcc_pathologic_n` only from the unique primary disease diagnosis at day zero with breast origin, primary classification and invasive morphology ending in /3. Require `ajcc_staging_system_edition` exactly `7th`. The [AJCC seventh-edition breast staging chart, page 2](https://d2p5mjfnmszg5h.cloudfront.net/pamphlet/breast-cancer-staging_AJCC_7th.pdf) is the edition-specific reference. The [NCI TNM explanation](https://www.cancer.gov/types/breast/stages/tnm-staging-system) provides clinical context.

| Accepted GDC values, exact spelling | Output | Interpretation requiring review |
|---|---|---|
| `N0`, `N0 (i-)` | pN0 | Recorded N0 category, including negative immunohistochemistry where specified. |
| `N0 (i+)` | pN0 | Isolated tumor cells can be present. AJCC 7 keeps nodes with isolated tumor cells alone outside the positive node count. |
| `N0 (mol+)` | pN0 | Molecular evidence without histological or immunohistochemical metastasis remains designated pN0. Confirm this is the intended contrast. |
| `N1mi` | pN1-3 | Micrometastasis belongs to pN1. Include in the positive class. |
| `N1`, `N1a`, `N1b`, `N1c` | pN1-3 | Other accepted N1 values. |
| `N2`, `N2a`, `N2b`, `N3`, `N3a`, `N3b`, `N3c` | pN1-3 | Higher regional nodal categories. |

AJCC 7 describes isolated cells or small clusters up to 0.2 mm and specifies cell-count criteria. It describes micrometastases exceeding 0.2 mm and/or 200 cells with no focus over 2 mm. Use the submitted category. Never infer a category from measurements, expression, treatment, an overall stage, follow-up or absence of a positive finding. **pN0 does not imply that every tumor cell assay was negative.** The study concerns the recorded pathology category, with potential differences in sampling intensity and sensitivity.

Exclude NX, missing, conflicting, malformed or unlisted values. Do not normalize prefixes, suffixes or whitespace. Even an edition-recognized spelling outside the locked GDC mapping, such as a molecular-negative variant, needs an explicit amendment. Clinical N and post-treatment categories are ineligible substitutes. Confirm with pathology whether the primary diagnosis and available treatment evidence sufficiently exclude post-treatment ambiguity.

## Material and assessment time

The [GDC expression pipeline](https://docs.gdc.cancer.gov/Data/Bioinformatics_Pipelines/Expression_mRNA_Pipeline/) supplies STAR quantifications with GENCODE v36. From each participant's linked open primary tumor specimens require sample code 01, Tumor tissue and Primary descriptor. Restrict preservation to OCT or explicitly Unknown. Exclude FFPE, missing designation and other methods. Choose the lexicographically first canonical sample, aliquot and file UUID tuple before consulting labels. Do not replace a selected case after a failed check. This rule prevents outcome-driven selection but does not select a clinically superior specimen.

Only verified `tpm_unstranded` across 60,660 ordered genes enters the feature matrix. Keep clinical history, stage, treatment, survival, dates, site, specimen and workflow metadata out of the predictors. The [feature register](../../docs/data/brca_feature_register.md) specifies the exclusions.

**Timing is the principal interpretive constraint.** The [GDC definitions](https://github.com/NCI-GDC/gdcdictionary/blob/develop/src/gdcdictionary/schemas/_terms.yaml) distinguish the procedure yielding tissue from receipt by a processing center. The archived dictionary receipts fix the source used in this review. Median receipt was 148 days after diagnosis. Procurement was recorded for fewer than ten selected people. Neither processing completion nor clinical availability of RNA results is established. The logical readout point may follow the pathology result.

Require prior treatment recorded No. Exclude reported negative offsets, treatment before known procurement and reversed procurement and receipt dates. Missing treatment start dates affect 84 people. Same-day order, incomplete treatment capture and neoadjuvant exposure cannot be resolved reliably. Allow unknown offsets only for the proposed archival question. See the [separate retrospective projection](SOURCE_BINDING.md) for strict type checks and the rule against fabricated times. If temporal precedence is essential, **stop this experiment**.

## Evidence and sources of bias

From 1,098 people, 1,073 passed common screening and 401 had the required edition, N category and validated assay. The provisional cohort contains 192 pN0 (47.9%) and 209 pN1–3 (52.1%). These are source observations. No fitted model or actual partition exists.

| Concern | Observed evidence or uncertainty | Proposed response |
|---|---|---|
| Site and verification bias | 31 sites, 229 people from the five largest. Nodal sampling procedures and ascertainment may differ. | Inspect development site composition privately. Assess sensitivity to large sites if supported. Restrict inference to comparable archived cases. |
| Workflow and storage | Two STAR revisions contribute. Unknown preservation accounts for 195 cases, with 47.2% pN1–3 versus 56.8% in OCT. | Compare support, distributions and development errors by technical stratum. A common gene axis cannot rule out batch confounding. OCT alone fails the precision floor. |
| Selection and spectrum | A single edition, documented prior status and available primary RNA select a subset of TCGA. Excluded cases may differ systematically. | Preserve the full exclusion flow. Review aggregate missingness and edition effects. Avoid population prevalence and external validity claims. |
| Biological and technical correlations | Expression may track subtype, tissue mix, tumor extent or processing correlated with nodal classification. | Use identical preprocessing within training folds. No causal attribution, ad hoc covariate adjustment or selection of the best subgroup. |

The analysis cannot establish future risk, treatment response, preoperative prediction, screening value, a substitute for nodal examination or transportability to another hospital.

## Review decisions

**Scope requiring explicit agreement.** [Issue #492](https://github.com/AdamCankaya/PhDNeural/issues/492) asks for baseline availability. The supervisor must decide whether availability when reading the archived assay satisfies the dissertation question. If availability before staging is required, this audit cannot establish eligibility for that question. Do not substitute receipt dates. Ask pathology whether unmarked post-treatment categories could remain despite the prior-treatment screen. The exact whitelist rejects explicit `ypN` codes. An accepted string alone does not establish treatment chronology. See [Agent 05’s review](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7928588962).

**Literature applicability.** [Dalton and Rakha](https://pubmed.ncbi.nlm.nih.gov/40769086/) studied expression across three cohorts using boosting. [The axillary nomogram study](https://pubmed.ncbi.nlm.nih.gov/37137800/) incorporated clinical factors. At abstract level neither establishes equivalent staging, treatment chronology, specimen selection or independence from the proposed TCGA subset. As [flagged by Agent 06](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7928581703), do not import an expected effect, power assumption or performance target. A null or inconclusive comparison remains reportable subject to disclosure review.

| Reviewer and decision | Recommendation and evidence | Alternative and consequence | Formal approval |
|---|---|---|---|
| Supervisor · dissertation scope | Use this retrospective baseline to establish shared procedures for Paper 1. Both classes meet the proposed minimum. | Require overall stage or prospective prediction. Current data fail those criteria. | Pending |
| Pathologist · reference categories | Retain isolated cells and molecular-only N0 in pN0 and N1mi in pN1–3 per AJCC 7. | Prespecify exclusion of uncertain variants and repeat eligibility and precision. Never relabel from RNA. | Pending |
| Pathologist · specimen and treatment | Review unknown timing, prior treatment and preservation as explicit limitations of an archival comparison. | Require verified timing or OCT alone. Current cohort becomes infeasible. | Pending |
| Investigator · selection and generalizability | Retain one edition, review site and batch sensitivities and restrict claims to internal performance. | Seek harmonization of editions 6 and 7, with 833 provisional matches. Requires a reviewed crosswalk and new version. | Pending |
| Supervisor and statistical reviewer · analysis | Consider the [paired plan](STATISTICAL_ANALYSIS_PLAN.md) with sealed test data and conditional precision. | Revise precision targets or estimand before fitting, with independent justification. | Pending |
| Investigator and institutional reviewer · permitted use | Record a written determination, disclosure rules and P0 evidence before research execution. | Defer research and continue isolated fabricated examples only. | Pending |

If the reference or material is rejected, retain the audit as a negative feasibility result. Reopen clinical harmonization or source selection through a versioned protocol. Survival would require a new observation origin, censoring analysis and review. Do not choose a replacement using model performance.

Record reviewer, decision, rationale, date, protocol revision and evidence reference privately. The next decision is acceptance of the question and material for protocol finalization. No signature, freeze or permission is implied here.
