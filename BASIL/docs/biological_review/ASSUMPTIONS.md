# Iris biological assumption register

Status entries are hypotheses for review, not findings. Sentinel maintains this file. Iris has no authority to approve or execute research.

| ID | Assumption to test | Class | Evidence needed | Owner / review | Linked decision |
|---|---|---|---|---|---|
| BA-01 | Retrospective ranking at RNA readout is sufficient without a future prediction horizon. | HYPOTHESIS / UNVERIFIED | Source schema, chronology audit and clinical interpretation. | 01, 05 and qualified clinical reviewer | BD-01 |
| BA-02 | Pathology fields represent the intended clinical concept consistently across records. | HYPOTHESIS / UNVERIFIED | Field definitions, conflict accounting and unknown handling. | 01 and qualified clinical reviewer | BD-02 |
| BA-03 | Eligibility can be established without label-derived or post-index selection. | HYPOTHESIS / UNVERIFIED | Predefined cohort rule and leakage review. | 01, 02 and 05 | BD-03 |
| BA-04 | Candidate adjustment variables are measured before the index and do not encode the label. | HYPOTHESIS / UNVERIFIED | Field-level availability and causal/clinical review. | 05 and qualified clinical reviewer | BD-04 |
| BA-05 | The selected assay has adequate authorized coverage and compatible specimen definitions. | HYPOTHESIS / UNVERIFIED | Inventory, QC and governance evidence. | 01, 05 and the institution | BD-05 |
| BA-06 | Curated pathway membership supplies a defensible biological prior for the stated comparison. | HYPOTHESIS / UNVERIFIED | Versioned references and identifiers, mapping audit, matched controls and sensitivity analysis. | 06 and 05 | BD-06 |
| BA-07 | A separately reviewed redesign may be feasible if BD-01 fails. | HYPOTHESIS / UNVERIFIED | Prespecified rationale and qualified review. | Adam, clinical reviewer and 05 | BD-07 |
| BA-08 | Engineering readiness alone could satisfy research authorization. Rejected by policy. | PROJECT | P0 governance requires distinct scientific, institutional and investigator evidence. | 07 coordinates. Adam decides | BD-08 |

Do not convert an assumption to supported based on model performance, synthetic fixtures, a discussion post, or unverified literature. Preserve contrary evidence and record who reviewed it.
