# Critical appraisal and claim boundaries

This assessment assigns weight to a particular claim. It is not a formal risk-of-bias score. Use [record-level limitations](../evidence_matrix.csv) alongside these judgments.

| Claim | Applicability | What the source supports | What remains to check |
|---|---|---|---|
| Biological NAS already exists | Direct precedent | [BioNAS sections 3–4](https://arxiv.org/pdf/1909.00337) use a reinforcement learning controller, a motif dissimilarity term, simulated sequences and ENCODE binding data | Compare exact feasible graph edits and any later peer-reviewed version before claiming a distinct mechanism |
| Random structure can be competitive | Direct methodological threat | [@Caranzano2026] distinguishes annotations from architectural sparsity | Check model-specific null construction, tuning symmetry and exclusions. Avoid saying all 29 were evaluated under identical controls |
| Automated NAS works for expression | Indirect endpoint evidence | [@Sun2023] studies molecular subtype tasks | Check independence and optimization budget. Gene ontology enrichment after prediction cannot establish prior-guided search |
| RNA may have limited nodal signal | Relevant but non-equivalent | [@Dalton2025] addresses cross-cohort prediction. [@Shriver2014] tests expression differences | Different estimands. Confirm specimen rules, treatment status, exact pN definitions, assay pipeline and participant overlap before comparison |
| Clinical features can accompany RNA | Indirect | [@Dihge2019, @Li2023] include mixed models | Separate clinical variables from expression and regional categories from axillary outcomes. Neither establishes timing in BASIL |
| AUC pooling matters | Direct design warning | [@Parker2007] identifies resampling bias mechanisms | Do not import bias magnitude. Evaluate a prespecified within-fold summary only after approval |
| Synthetic research data are permissible | Unsupported | [@Wahler2024] studies augmentation in a different context | P0 explicitly prohibits fixture promotion. No external study overrides that gate |

## Which graph properties were controlled?

The indexed [publisher methods](https://academic.oup.com/bib/article/27/4/bbag425/8753615) specify total associations and features per pathway in equations 4 and 5. These constraints alone do not fix how many pathways each gene connects to. The repeated-randomization analysis around Figure 4 identifies five feasible networks. This is a subset and does not establish how every model was randomized. Before claiming a difference, inspect code, supplements and the realized degrees under each comparator. For BASIL, check both margins, duplicate edges, coverage, connectedness where required and whether graph draws are sufficiently distinct. Record failed draws and the selection rule.

## Endpoint cross-check for Agents 01 and 05

The [AJCC 7 breast table, page 2](https://d2p5mjfnmszg5h.cloudfront.net/pamphlet/breast-cancer-staging_AJCC_7th.pdf#page=2) distinguishes isolated tumor cells and molecular positivity in pN0 categories from pN1mi. The [provisional mapping](https://github.com/AdamCankaya/PhDNeural/blob/c64326d63dfc06e4159bded1ce9c6f2ec29d7204/BASIL/experiments/brca/endpoint.md) groups listed pN0 variants together and includes pN1mi in pN1–3. NX remains unknown. This is a terminology cross-check. Pathology review must resolve actual coding, treatment and timing ambiguity. Missing timing does not imply an untreated specimen. Preserve unknowns and report exclusions.

The [independent recommendation](https://github.com/AdamCankaya/PhDNeural/blob/ef15c02cb1c5f2fcbfe2d7853cfc98017ee2e006/BASIL/docs/scientific_review/A2_INDEPENDENT_RECOMMENDATION.md) supports review only. If availability before staging is required, stop and redesign. The abstracts above are unsuitable as power inputs or independent validation of the selected subset.
