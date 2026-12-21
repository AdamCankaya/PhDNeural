# Decision record · One framework, five independent disease models

**Status** — Proposed for S1 approval by 30 April 2027. Reassess after the S3 replication and lock the approved studies by 31 March 2028. [Roadmap](ROADMAP.md) · [Completion gates](COMPLETION_CRITERIA.md)

## What must be decided

Approve a common experiment runner with a disease adapter for each study. The scientific unit is the independent study. A shared implementation makes differences in evaluation easier to detect. Each disease owns its endpoint, preprocessing fit, search state, model parameters, checkpoints, calibration and final predictions. A–E are comparison arms inside each study. Five disease models therefore require multiple comparison runs per disease.

| Option | Strength | Risk | Decision rule |
|---|---|---|---|
| Five separate codebases | Flexible schemas | Split, budget and reporting rules can diverge | Use only for a documented incompatible dependency behind an adapter |
| One shared trained network | Potential transfer | Different labels, tissues, consent and domain shifts complicate attribution | Defer to a separate transfer-learning protocol |
| Shared implementation, independent training | Reusable tests and comparable estimators | Hidden shared state or overgeneralized endpoints | Preferred if isolation and adapter tests pass |

## Candidate module boundaries

| Proposed boundary | Contract | Owner of fitted state |
|---|---|---|
| src/data/adapters | Emit stable study and participant IDs, specimen ID, eligible covariates, assay, label, index time and provenance | None. Validate schema before transformation. |
| src/data/splitting and preprocessing | Produce grouped splits, fit transformations within a training fold and serialize feature order | Study and fold |
| src/biology | Resolve versioned annotation identifiers, report mapped coverage, generate real and matched control masks | Versioned public prior can be shared. Data-selected masks remain fold-local. |
| src/models and src/search | Validate dimensions, apply A–E protocols, reset optimizer and initialization, record search and resource use | Study, fold, track, search replicate and trial |
| src/evaluation | Consume frozen predictions, verify split provenance, calculate paired contrasts | Study and evaluation protocol |
| experiments/<disease> | Store reviewed configuration and synthetic test specification | Keep real patient-level outputs in the approved data environment |

Use an artifact key containing study, data version, endpoint version, split hash, fold, track, seed and trial. Refuse an existing directory whose manifest differs. Record code revision, annotation version, environment, search budget and exclusions. Never reuse a fitted scaler, sampler history, checkpoint or label encoder across diseases.

## S1 eligibility review

| Study | First action | Stop or redirect when |
|---|---|---|
| Breast cancer | Verify TCGA-BRCA stage fields, duplicate specimens and stage distributions. Choose one task. | Tissue type becomes a shortcut or the endpoint is undocumented |
| Rheumatoid arthritis | Audit GSE42861 for labeled independent participants. Keep GSE71841 as a small demonstration. | Diagnosis can be recovered from modality masks or cohort identity |
| Alzheimer’s disease | Verify ADNI agreement and same-participant assay and diagnosis timing | Permissions, visit alignment or labels cannot be verified |
| Type 2 diabetes | Review KORA eligibility and a GSE184050 alternative | Endpoint-defining tests or future assays would enter inputs |
| Parkinson’s disease, provisional | Audit GSE111629 and GSE145361, overlap, treatment, blood source and platform | Cases and controls cannot be compared on a common assay |

For each candidate document endpoint prevalence, achievable interval precision, independent sites, missingness by class, legal restrictions, baseline eligibility and an evaluation design. Derive sample requirements from the planned metric and desired precision. Record uncertain feasibility explicitly. Aging is auxiliary. Use single-assay static inputs first. Omit unsupported severity heads and any fabricated visits.

## Prototype and approval

1. S1 — agree on a minimal record and output manifest with the supervisor. Implement a BRCA development run with A and a fixed MLP. A synthetic second adapter must accept a different feature order and endpoint without branching in the evaluator.
2. S2 — freeze the BRCA benchmark contract. Compare identical participant manifests across A–D. Repeat after reversing dataset order and verify deterministic output within declared tolerance.
3. S3 — add the next eligible independent cohort and E. Run each alone and sequentially. Deliberately inject a checkpoint from another disease and require a hard failure. Verify feature IDs, label domains, split hashes and search state on resume.
4. S4 — approve or reject each remaining adapter using the same eligibility form. Train all approved studies independently. If the target is blocked, apply the [committee process](COMPLETION_CRITERIA.md) before evaluating.
5. S5–S6 — reproduce one complete held-out evaluation per approved study. Aggregate only authorized summaries. Store exceptions and exclusions with the reproducibility report.

**Decision record to sign.** Date, supervisor, student, choice, evidence from both adapter tests, allowed shared resources, disallowed state, data permissions, unresolved risks, effect on timelines and next review date. A failure of isolation blocks replication until corrected. A null effect does not.
