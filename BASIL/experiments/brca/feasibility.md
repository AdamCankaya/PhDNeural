# Endpoint comparison and statistical feasibility · 21 December 2026

[Endpoint card](endpoint.md) · [Precision worksheet](precision_worksheet.json) · [Source dictionary](../../docs/data/brca_dictionary.md) · [Implementation](../../src/data/adapters/brca/feasibility.py)

## Selection before fitting

The [preview plan](../../docs/plans/RESEARCH_PREVIEW_2027-04-30.md) specifies overall stage as the first candidate. We assessed clinical meaning and consistency within edition, independence of the label from the proposed RNA input, timing, representation and attainable precision. No performance estimate or fitted model entered the ranking. The investigator selected AJCC 7 regional nodal status for review. Cohort and target approval remain open.

All cross-sectional candidates use one independently selected archived primary breast tumor per person, assessed at expression readout against the primary diagnosis. The common screen yields 1,073 people before edition and label rules. Each count below is a separate intersection with the STAR screen. Candidates overlap and must never be added. Exclusions include out-of-scope editions, unavailable fields and invalid labels. Counts and precision estimates are separated below. Labels are available at pathology assessment and excluded from the expression matrix.

| Rank and question | Clinical definition and overlap | Class support and projected precision | Decision and limitation |
|---|---|---|---|
| 1 · Can expression characterize recorded regional node involvement? | AJCC 7th, pathologic N. 410 clinical labels before the assay screen. 401 matched, 672 outside the definition. | 192 pN0 and 209 pN1–3. Pooled recall half-widths 0.078 and 0.075. | **Provisional choice.** Single edition, interpretable anatomic boundary and adequate representation. Pathologic sampling, ascertainment and selection into this edition may vary by site. |
| 2 · The same question across editions | 6th and 7th pathologic N, hypothetical common mapping. 852 clinical labels, 833 matched, 240 outside. | 412 and 421. Estimated test 168, development 665. Half-widths 0.054 and 0.053. | More precision but coding criteria, isolated cell conventions and eras require clinical harmonization. Keep as sensitivity proposal only. |
| 3 · Can expression classify ordered overall stage? | 7th, ajcc_pathologic_stage. 412 mapped clinical labels, 402 matched, 671 outside. | Stage I 61, II 233. III and IV cells withheld together to prevent differencing. Stage IV fails even the 20-per-fold floor. Stage I alone projects 48 in development, half-width 0.136. | Preserves anatomic progression. Depends on T, N and M. The missing stage IV support cannot be repaired by fewer folds. |
| 4 · Overall stage across editions | 6th and 7th, same broad stage groups. 850 clinical labels, 830 matched, 243 outside. | I 143, II 486, III 190, IV 11. Pooled half-widths approximately 0.090, 0.049, 0.079 and 0.285. | Added edition uncertainty and persistently inadequate stage IV support. No post hoc removal or grouping of metastatic cases. |
| Outside scope · Can we estimate death by 1,825 days? | Index diagnosis to fixed horizon. In the same common screen 95 deaths recorded within the horizon, 50 documented beyond it, 928 unresolved by this projection. | Insufficient ascertainment for a complete binary comparison. Even 50 known survivors would leave 40 for development, worst-case half-width 0.148. | Clinically meaningful future outcome. Needs a valid at-risk origin, censoring assumptions, fuller follow-up retrieval and survival methods. No prognosis claim or model change. |

For the follow-up screen count only recorded death with positive days to death, or recorded alive with no death date and primary diagnosis last follow-up through day 1,825. Death after the horizon also establishes observation beyond it. This is a diagnostic of these specific fields, not a survey of all longitudinal records. Never delete early censoring to create a convenient negative class. Survival information does not change the nodal flow.

The [GDC diagnosis dictionary](https://api.gdc.cancer.gov/v0/submission/_dictionary/diagnosis) separates overall stage, T, N and M. Stage grouping uses I, IA, IB → I, II, IIA, IIB → II, III, IIIA, IIIB, IIIC → III and IV → IV, each with the exact Stage prefix. Missing, Stage X or unsupported strings have no mapping. A T-only endpoint changes the question to local extent. It would need separate adjudication of nonstandard subcategories. Receptor subtype would require independent assay ascertainment and explicit exclusions for RNA-derived labels. Neither has an approved definition. A binary stage split would discard clinically important distinctions and was not justified by the audit.

Clinical rationale follows the [AJCC sixth-edition breast chapter](https://www.facs.org/media/4btlw44s/ajcc_6thed_cancer_staging_manual_part2.pdf), the [AJCC seventh-edition breast staging reference](https://d2p5mjfnmszg5h.cloudfront.net/pamphlet/breast-cancer-staging_AJCC_7th.pdf) and [NCI pathology categories](https://www.cancer.gov/types/breast/hp/breast-treatment-pdq). The pN classification concerns regional involvement at pathology. A pN0 result can include isolated tumor cells. Confirmation of the local pathology interpretation is required.

## Precision and partition design

The minority class represents 47.9% of 401 people. Reserve ceiling(n/5) in each class once, after review. These are calculated design sizes, with no actual patient assignments. Patient grouping and stratification must take priority over rounding.

| Population | pN0 | pN1–3 | Total | Maximum approximate 95% recall half-width by class |
|---|---:|---:|---:|---|
| Independent test, sealed | 39 | 42 | 81 | 0.150, 0.145 |
| Pooled development | 153 | 167 | 320 | 0.078, 0.075 |
| One of five validation folds | 30–31 | 33–34 | 64 if remainders balanced | 0.166–0.168, 0.159–0.162 |
| Complementary training fold | 122–123 | 133–134 | 256 if balanced | No validation precision claim |

The [Wilson score interval](https://doi.org/10.1080/01621459.1927.10502953) has its maximum half-width at an observed fraction of one half. Use h(n) = 1.96 / (2√(n + 1.96²)). A 0.10 target requires at least 93 observations per class in development, since h(92) = 0.1001 and h(93) = 0.0996. Width is twice the half-width. This is a planning approximation for marginal recall under independent people. Shared training sets and site clustering may increase uncertainty. Individual folds and the sealed test have wider intervals. No model score is assumed. AUROC precision and paired difference power cannot be inferred from these counts alone.

Require at least 20 of each class per validation fold and both classes in training. This pragmatic floor limits unstable denominators. It does not ensure the pooled target by itself. Before fitting, check 5, 4, 3, then 2 patient-stratified folds and retain the largest feasible K. With balanced single-person groups, 125 eligible per class supports five, 117–124 supports four, and fewer than 117 fails the pooled target. If grouping constraints prevent balanced allocation, explicitly recheck both the pooled and fold minima. Stop if none qualifies. No fallback after scoring.

## Sensitivity to representative and selective missingness

- Retaining 90% or 75% of each class, rounded down, leaves 137/150 or 115/124 in development. Five folds remain possible. Retaining 60% leaves 92/100 and fails precision. The worksheet records the integer arithmetic.
- Restricting to recorded OCT would leave 89/117 before reservation, below the required negative support. Unknown preservation accounts for 195 people and needs domain review. Its node-positive share is 92/195 (47.2%), against 117/206 (56.8%) for OCT. Handling differences could create a spurious expression signal.
- Fewer than ten people have documented procurement offsets. A strict dated pre-staging or prospective task fails. Missing treatment-start dates affect 84 people even with the prior-treatment screen. Requiring complete timing would select a different population.
- There are 31 sites. The largest contributes 74, the largest five contribute 229 and ten sites have one observed class. Keep small site cells private. Quantify composition in development, inspect workflow and preservation strata, and propose a separate large-site holdout sensitivity before claiming portability.

Use the [paired evaluation policy](endpoint.md) for conditional uncertainty. [Robin et al.](https://doi.org/10.1186/1471-2105-12-77) describe paired ROC comparisons. Resampling settings and the minimum valid replicate count are local design choices. Compare both models on the same development people and report seed variability separately. This feasibility exercise is not a formal power analysis.
