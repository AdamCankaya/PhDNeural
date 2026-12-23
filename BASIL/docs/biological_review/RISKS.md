# Iris biological and lifecycle risk register

| ID | Risk | Level / state | Early warning | Mitigation and checkpoint | Owner |
|---|---|---|---|---|---|
| BR-01 | Chronology ambiguity creates lookahead or mislabels prediction time. | HIGH / OPEN | Missing or incompatible index, specimen, outcome or follow-up dates. | Freeze a reviewed prediction contract. reject future/missing timing. BD-01 human review. | 01, 02, 05. Adam / qualified reviewer |
| BR-02 | Pathology stage and T category are conflated or unknown is assigned to a favorable class. | HIGH / OPEN | Conflicting fields, stage X, null or unsupported substage. | Explicit concept mapping and loss/exclusion accounting. BD-02 review. | 01. qualified clinical reviewer |
| BR-03 | Eligibility or repeated specimens cause selection bias or participant leakage. | HIGH / OPEN | Post-outcome eligibility, overlapping identities, duplicated specimens. | Approve patient-level eligibility and identity policy before partitioning. BD-03. | 01, 02, 05. 07 coordinates governance |
| BR-04 | Confounding, label proxy or post-index variable inflates apparent association. | HIGH / OPEN | Direct target components or future information in features. | Field-level allowlist, causal rationale, sensitivity plan. BD-04. | 02, 05. clinical reviewer |
| BR-05 | Assay/specimen heterogeneity is hidden by aggregation or incompatible measurement. | MEDIUM / OPEN | Mixed platforms/specimens, batch or coverage differences. | Document source and QC. justify one assay or prespecify harmonization. BD-05. | 01, 05. institutional authority |
| BR-06 | Pathway selection or mapping makes the biological prior circular or unsupported. | HIGH / OPEN | Untraceable identifiers, outcome-informed pathway choice, unmatched controls. | Independent literature/database review and locked matched controls. label biological benefit **HYPOTHESIS / UNVERIFIED**. BD-06. | 06, 05. Adam |
| BR-07 | Endpoint substitution after feasibility results biases conclusions. | HIGH / OPEN | Outcome changes after examining model results. | Predefine alternatives and multiplicity/interpretation. human approval before change. BD-07. | Adam. qualified clinical reviewer. 05 |
| BR-08 | Research proceeds without authorization or synthetic and patient data are mixed. | CRITICAL / OPEN | Missing authorization/provenance or research workflow sees synthetic artifact. | Preserve all five P0 conditions and 18-item register. fail closed. BD-08. No real-patient execution authorized here. | 04 controls. 07 evidence. Adam and institutions authorize |

## Evidence classes

Maintain primary source or approved dataset evidence separately from synthetic demonstrations and unverified biological hypotheses. Label any unsupported mechanism, pathway rationale or expected benefit **HYPOTHESIS / UNVERIFIED**. Iris may identify questions and risks. only qualified reviewers and the investigator can make their assigned decisions.
