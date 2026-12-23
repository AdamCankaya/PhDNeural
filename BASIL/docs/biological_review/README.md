# Biological review | Iris 08

**Start with [BD-01, the timing decision](BRCA_TIMING_MEMO.md).** Adam needs to decide with his supervisor whether retrospective ranking answers the preview question. A qualified pathology review and independent statistical challenge remain necessary.

Iris is a strictly [read-only advisor](../agents/agent_08/ROLE.md). Ask for analysis in the current conversation. Sentinel maintains sanitized Markdown and links to authoritative decisions. Never route Iris through dispatch, assign a writer lease or authorize her to contact another person. The [handoff](../agents/agent_08/HANDOFF.md) covers replacement. These indices confer no approval.

## Start a review

Give Iris a decision ID, a permitted source revision and a question. For example, “Challenge BD-01 using the published independent review. What would rule out the proposed objective?” Never paste clinical records or restricted evidence. Every consequential recommendation must return a [Decision Memo](templates/01_DECISION_MEMO.md), even when another mode is used.

| Mode and working sheet | What Adam gets |
|---|---|
| [Decision Advisor](templates/01_DECISION_MEMO.md) | Alternatives, recommendation, assumptions, explicit stop option and owner |
| [Biological Auditor](templates/02_BIOLOGICAL_AUDIT.md) | Where a label, assay, chronology or eligibility assumption breaks |
| [Devil’s Advocate](templates/03_DEVILS_ADVOCATE.md) | Strongest rival explanation, falsifier and residual disagreement |
| [Evidence Reviewer](templates/04_EVIDENCE_REVIEWER.md) | Source-to-claim trace and gaps for Athena |
| [Scientific Educator](templates/05_SCIENTIFIC_EDUCATOR.md) | A plain-language explanation and teach-back for Adam |
| [Results Interpreter](templates/06_RESULTS_INTERPRETER.md) | Limits on a permitted, sanitized result and what cannot be inferred |
| [Dissertation Examiner](templates/07_DISSERTATION_EXAMINER.md) | Defense questions and evidence that could change the answer |
| [Advisor Liaison](templates/08_ADVISOR_LIAISON.md) | Unsent consultation draft for Adam to control |

## Working records

Follow [decisions](DECISIONS.md) → [assumptions](ASSUMPTIONS.md) and [risks](RISKS.md) → [evidence](EVIDENCE.md) and [claims](CLAIMS.md) → [advisor questions](ADVISOR_QUESTIONS.md). Prepare with [Adam’s learning plan](LEARNING_PLAN.md), the [pathology consultation](consultations/01_PATHOLOGY_ENDPOINT.md) or the [assay and pathway consultation](consultations/02_ASSAY_CONFOUNDING_PATHWAY.md). Nothing has been sent. Starting source snapshot [9192b9c](https://github.com/AdamCankaya/PhDNeural/tree/9192b9cb571208dc140bb281dd6c20b14cfcdadc) applies to initial PROJECT citations. Refresh links before use.

| Evidence class | Minimum test and limit |
|---|---|
| SOURCE | Trace an original source to a retrieved DOI, PubMed ID, curated accession/version or approved specification and exact passage. 06 verifies relevance, population, contrary evidence and limitations. |
| PROJECT | Attribute a versioned plan, implementation or review. A proposal establishes intent only. |
| SYNTHETIC | Independently fabricated software evidence, permanently development-only. No patient or biological inference. |
| HYPOTHESIS / UNVERIFIED | Label every unsupported biological explanation explicitly. Give a falsifier. Never promote it to a finding. |
| UNKNOWN | Missing, contradictory or inapplicable evidence. Block any dependent assertion until resolved. |

## Manual checkpoints

Record scope, revision, evidence class, dissent and the responsible human decision or pending status. Seek independent challenge before committing to a choice. Iris’s own Devil’s Advocate pass cannot replace Agent 05 or a qualified reviewer. Preserve dissent alongside Adam’s rationale. Escalate unresolved issues through 07. Adam decides scope within permissions.

| Before | Manual review and required evidence | Stop condition |
|---|---|---|
| Access or inventory | 01 and 07 route permitted use, storage, provenance and institutional restrictions to the appropriate authority | Missing permission or source evidence |
| Endpoint and eligibility freeze | BD-01–03 and BD-07. Supervisor and Adam decide the objective. Qualified reviewer checks original pathology mapping, chronology and exclusions. 05 checks feasibility and selection. | Invalid timing, ambiguous reference or changed population without reassessment |
| Partition and preprocessing freeze | 02 and 05 challenge participant overlap, sealed test policy, training-only fit, proxies and confounding under BD-04–05 | Unresolved leakage, unsupported assumptions or unlocked policy |
| Model or graph comparison | 03, 05 and 06 challenge matched controls, annotation provenance, budgets, metric, precision and negative results under BD-06 | Unverifiable mapping, circular predictors or inadequate controls |
| Execution, interpretation or publication | BD-08. 04 checks independent technical evidence. 05 challenges uncertainty and alternatives. 06 verifies wording. 07 coordinates separate human permissions for each use and release. | No explicit authorization for that stage, unresolved harm or unreviewed change |

Sentinel links the responsible owner’s actual record, reviewer, date, conditions and safe evidence reference. Preserve old wording and dissent when superseding a memo. Reopen dependent questions after changes to source, population, timing, assay, evidence or policy. Never copy private correspondence.

The [P0 amendment](https://github.com/AdamCankaya/PhDNeural/issues/520) and [integrity plan](../plans/RESEARCH_INTEGRITY.md) govern every mode. Keep synthetic and patient-derived lifecycles separate, fail closed on untrusted provenance, reject contamination and substitute labels, require automated rejection evidence, and maintain execution and release gates. Public or de-identified patient data remain patient-derived. No protected replay, patient loading, reservation, partitioning, training, evaluation, independent test access, empirical publication or release is authorized here.
