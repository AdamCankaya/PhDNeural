# Reporting and release checklist

Use [TRIPOD+AI](https://doi.org/10.1136/bmj-2023-078378) as applicable to prediction methods. This project crosswalk is selective. Complete the official checklist before submission and justify omitted clinical items. It conveys no approval.

| Section | Evidence needed before writing in the past tense |
|---|---|
| Title and abstract | Retrospective archival characterization, source, population, prespecified comparison, development or independent evaluation clearly named |
| Setting and eligibility | Data permissions, dates, edition, index event, specimen selection, site mix, exclusions, treatment ambiguity and missingness |
| Predictors and target | Assay and ordered axis, feature availability, independent reference mapping, exclusions of stage proxies, treatment and follow-up |
| Sample size | Class support and estimand-specific precision reviewed by 05. Explain any downsampling, failures or deviations |
| Methods | Patient grouping before fitting, inner selection and outer assessment, sealed test custody, code and environment pins, graphs, budgets, thresholds, calibration plan |
| Results | Approved cohort flow and denominators, missing predictions, paired differences, uncertainty scope, point estimates and subgroup limits. Report all prespecified arms |
| Interpretation | Clinical and temporal limitations, nontransportability, site effects, negative findings, sensitivity to randomization and unresolved precision |
| Availability | Ethics and access determination, funding, competing interests, code revision, controlled data route, permitted outputs and replication evidence |

## Non-negotiable project controls

Apply [P0 v1.0.0](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7904482795) across acquisition, preprocessing, search, caches, prediction, figures and export. Separate identities, storage and execution. Validate trusted lineage and reject missing, stale, mismatched or unverifiable evidence. Require zero synthetic records and no fallback in research. Never transfer fitted state or demonstration outputs. Label fixtures **SYNTHETIC · DEVELOPMENT ONLY · INELIGIBLE FOR SCIENTIFIC EVIDENCE**. Require mandatory contamination rejection tests, independent verification and explicit approval for each permitted use.

No research partition, training or release is authorized by these documents. Require approved endpoint and participant policy, verified access and use, leakage and training-fold controls, independent isolation evidence and investigator authorization. Keep small cells and individual outputs private. An independent operator must regenerate reviewed aggregate tables and graphics from the exact permitted run. An ordinary test pass does not establish eligibility.
