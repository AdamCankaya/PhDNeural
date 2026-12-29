# Atlas · A2 acceptance and upstream readiness

28 December 2026 · Review candidate against main `717af58` · **Provisional, no approval or research execution**

The question is whether archived primary breast tumor expression distinguishes recorded AJCC seventh-edition pathologic N at the index diagnosis. This is a cross-sectional comparison with no future horizon. The data cannot establish that a result was available before staging, surgery or treatment. A date of receipt is not a proxy for any of these events.

## Acceptance checklist

| Check | Evidence and limitation | Disposition |
|---|---|---|
| A1 source and identity | [Access](../../docs/data/brca_access_register.md), [historical inventory](../../docs/data/brca_inventory.md), [A1 report](../../docs/data/brca_A1_acceptance.md), [independent synthetic confirmation](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8081151901). Original participant roster, assay parent and both exclusion orders need independent verification. | Synthetic evidence only. R8 open |
| Card and machine interface | [Card](endpoint.md), [specification](endpoint.schema.json), [constant-value validation schema](endpoint.validation.schema.json), [validator](../../src/data/adapters/brca/endpoint.py). Binary order pN0 then pN1-3, positive column 1. Status PROVISIONAL and training disabled. | Mapping unchanged at 1.0.0. Clinical ratification pending |
| Population | [Dictionary](../../docs/data/brca_dictionary.md), [selection](../../src/data/adapters/brca/feasibility.py), [flow template](A2_FLOW.md). No replacement after a selected specimen fails timing. | Verify two-way identities before reducing repeats |
| Target and time | [Baseline cases](../../tests/test_brca_endpoint.py), [additional boundaries](../../tests/test_brca_a2_boundaries.py), [audit tests](../../tests/test_brca_research_audit.py). Single candidate primary, not the best of several diagnoses. | Test evidence cannot determine real event order |
| Inputs and B1 | [Upstream crosswalk](../../docs/data/brca_B1_upstream.md), [feature register](../../docs/data/brca_feature_register.md). Only verified ordered gene-level tpm_unstranded. | Fabricated compatibility only. No promotion into a dated clinical loader by imputing dates |
| B2 grouping | One case UUID with a bijective complete submitter barcode. Conflicting aliases or shared descendants halt the join. Multiple eligible samples resolve by canonical sample, aliquot, file UUID before labels. One selected row per person. | Ada must bind the final eligible roster and policy, group before preprocessing, and invalidate stale assignments after changes |
| Statistics | [Analysis proposal](STATISTICAL_ANALYSIS_PLAN.md) and [worksheet](precision_worksheet.json). For each fixed seed, report pooled development out-of-fold AUROC for each model and the paired MLP minus elastic net difference. Higher is better. Never use outer scores for selection. Before fitting, decide whether to add the descriptive same-fit diagnostic in the [analysis plan](STATISTICAL_ANALYSIS_PLAN.md), weighting within-fold AUROCs by positive–negative pair counts. Flag a sign change or tie without inferring superiority. Probability ≥0.50 calls pN1-3. Paired participant intervals conditional on fits do not capture refitting uncertainty. | No test reservation, automatic fold reduction or claim of power |
| Authorization | [Institutional checklist](../../docs/data/brca_institutional_review.md), [scientific decisions](A2_SCIENTIFIC_REVIEW.md), [Sage response](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8051017815). | Investigator hold. Independent review, execution and release are separate gates |

### Exact label boundary

The positive class accepts N1, N1mi, N1a/b/c, N2, N2a/b and N3, N3a/b/c individually as spelled in the JSON. Slash notation here abbreviates the list only. The negative class accepts N0, N0 (i-), N0 (i+) and N0 (mol+). No trimming, recoding NX, prefix stripping or guessing a category from T, M, overall stage, treatment, a second diagnosis or follow-up. A sole primary need not be the sole diagnosis. Reject multiple primary flags even when labels agree. The exact value “Unknown” is accepted only in the specified preservation rule, never as a known outcome or negative treatment history.

### Change control

This revision tightens the fabricated example validator to require a nonblank unique participant key and reject surrounding whitespace and case-equivalent repeats. This convenience check never authenticates a participant. Live identity and the protected join remain separate. It changes the normalized `endpoint.py` software hash in [audit construction](../../scripts/audit_brca_preview.py) even though neither schema, the fixture, the mapping nor assay values changed. Preserve previous software records and [receipt evidence](SOURCE_BINDING.md). A strict replay against earlier software must stop. Sentinel must pin the new candidate independently. A protected rerun needs separate authorization and a new parent-linked verification. Do not regenerate historical hashes or carry previous integration results forward.

## Decisions for review

Each row is **pending**. These are alternatives for human review only. None is a selectable production mode. Each change needs a versioned protocol, refreshed source and feature review, independent eligibility reconciliation, and recalculated feasibility before any partition. Do not choose using observed performance.

| Owner | Proposed rule | Alternative specification and consequence |
|---|---|---|
| Supervisor and investigator | Retrospective characterization only, day-zero invasive primary and archived assay. | If the question must be pre-staging, require independently dated acquisition, result availability before nodal assessment and treatment chronology. Stop under the current evidence. Never substitute receipt. |
| Pathologist | Retain the exact mapping including isolated tumor cell variants in pN0 and N1mi in pN1-3. Verify original versus post-treatment coding. | If only macrometastatic involvement is defensible, require a separately adjudicated mapping and exclude N1mi and unresolved burden. Do not silently relabel them negative. Require independent evidence for unsuffixed or ambiguous codes. |
| Pathologist and investigator | Require prior_treatment No. Allow missing procurement, receipt or treatment starts as uncertainty. Exclude known inversions. | For a documented pretreatment subset require independently supported procurement and treatment history, resolve same-day order or exclude. Negative offsets are outside this definition, not proof of impossible biology. |
| Pathologist and assay lead | Permit explicit OCT and Unknown, exclude FFPE and absent preservation. | OCT-only sensitivity population, applying preservation before the same outcome-blind selection. Record changed specimen identities privately. No outcome-dependent rescue. |
| Investigator and data custodian | Enforce one primary, one linked specimen per participant, stage edition 7th only. | If a different index or pooled editions are required, obtain independent clinical linkage and an approved harmonization table first. Otherwise exclude, never pick the first label available. |
| Supervisor and statistician | Review selection bias, site/workflow and preservation sensitivity. Approve the patient split, class minima, threshold, paired intervals, seed and failed-fold policy as one plan. | A site-held-out estimand or changed threshold requires a new design. If support fails, withhold comparison pending redesign. Never use the sealed set to fix support. |
| Investigator, institution and independent verifier | Decide ethics and permitted use, custody, retention, backup, disclosure, R8 reviewer independence, model baseline scope, freeze and execution separately. | Withhold protected work until documented. Release needs its own authorization even if execution is later approved. |

## Reproduction

From the repository root use the project interpreter and synthetic inputs only.

```powershell
.\.venv\Scripts\python.exe -m pytest -q --tb=short --maxfail=3 BASIL/tests/test_brca_endpoint.py BASIL/tests/test_brca_a2_boundaries.py BASIL/tests/test_brca_research_audit.py BASIL/tests/test_brca_loader_provisional.py BASIL/tests/test_brca_loader_combined.py
```

Require all selected cases to run. Reconcile the two JSON files, the class order and positive column, the synthetic example and the source-code fingerprint separately. Passing these checks does not establish source authenticity, independent integration, clinical validity or authorization.
