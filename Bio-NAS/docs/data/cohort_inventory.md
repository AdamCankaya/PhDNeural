# Cohort eligibility for five disease studies

[Framework decision](../plans/SHARED_FRAMEWORK.md) · [Candidate source register](cohort_inventory.csv) · [2026 acquisition notes](inventory_2026.md)

The Spring 2027 audit must establish eligible participants and labels before study enrollment. Counts of available records do not establish statistical power. Use a single baseline assay first. Longitudinal measurements are optional. Each study must have a dated endpoint definition, permissions, assay and participant join, missingness report and precision justification.

| Target | Candidate | Eligibility decision |
|---|---|---|
| Breast cancer | [TCGA-BRCA](https://portal.gdc.cancer.gov/projects/TCGA-BRCA) | Development anchor. Verify pathological stage source, baseline molecular measurements and unique patient counts. The seven-case discovery result yielded no usable serial pairs. |
| Rheumatoid arthritis | [GSE42861](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE42861) | Review 689 listed samples for usable independent participants. [GSE71841](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE71841) has 12 cases and 12 controls, useful for smoke checks. Avoid label leakage through cross-cohort missingness. |
| Alzheimer’s disease | [ADNI](https://adni.loni.usc.edu/data-samples/adni-data/) | Confirm agreement, assay access, baseline visit and labels. The acquisition scaffold cannot prove eligibility. |
| Type 2 diabetes | KORA F4/FF4, backup [GSE184050](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE184050) | Verify access. Choose prevalent disease or future transition and exclude target-defining and post-index features. |
| Parkinson’s disease, provisional | [GSE111629](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE111629) and [GSE145361](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE145361) | Audit blood methylation, participant overlap, assay compatibility, medication and site confounding. Do not assume the studies are independent. |

The 2026 GSE87571 epigenetic aging demo remains auxiliary and cannot fulfill a disease slot. The CSV retains legacy access notes for provenance. Revalidate access before using any source. Review unresolved gaps by October 2027. A reduction to two or three studies requires [committee approval](../plans/COMPLETION_CRITERIA.md).

For optional serial work consult the [matching specification](matching_strategy.md). Sample-type rank orders records in the legacy pipeline. It cannot establish observed elapsed time.
