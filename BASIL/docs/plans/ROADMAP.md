# Six-semester research roadmap

> [Seven permanent roles](../agents/INVESTIGATOR_GUIDE.md) · [Operational workstreams](../agents/WORKSTREAMS.md). Agent 04 coordinates engineering and 07 coordinates approval evidence. STREAM-A-01 and STREAM-B-01 are operational priorities, separate from research milestones A1–E5. Only applicable human authorities can approve research.

[Open the visual timeline](../../phd_basil_timeline_dashboard.html) · [Canonical task list](../../phd_basil_master_plan.md) · [Live backlog](https://github.com/AdamCankaya/PhDNeural/issues?q=is%3Aissue+is%3Aopen+label%3Aphd-sync)

The dissertation develops an algorithm that learns how much biological connectivity to retain. One framework trains a separate model for each disease. A single reliable assay per study is sufficient. Longitudinal modeling, additional modalities, multitask heads, distributed infrastructure and an interactive clinical interface are optional.

## Decision calendar

| Term | Research and code | Decision and evidence required | Written work | Issues |
|---|---|---|---|---|
| S1 · Spring 2027 | Audit endpoints and access. Demonstrate the BASIL v0.1 research preview on 30 Apr using patient-level BRCA splits. | 30 Apr · choose eligible cohorts and approve the shared framework | 15 May · initial baseline results, Paper 1 methods, protocol, proposal and Chapters 1–2 | #491–494 |
| S2 · Summer 2027 | Compare classical, dense, rewired and biological models on the same BRCA folds. | 31 Jul · demonstrate D versus C across seeds, verify graph controls and freeze compute budgets | 15 Aug · Paper 1 draft with results, figures, ablations and limitations, plus Chapters 3–4 | #495–498 |
| S3 · Fall 2027 | Implement adaptive retention and test on a second disease | 31 Oct · audit the algorithm, costs and remaining access | Aug–Oct · internal review and revisions. 15 Nov · submit Paper 1, draft Chapter 5 | #499–502 |
| S4 · Spring 2028 | Complete separate training runs across five eligible diseases | 31 Mar · lock scope and configurations, obtain any written exception | 15 Apr · submit Paper 2, draft Chapter 6 | #503–506 |
| S5 · Summer 2028 | Evaluate frozen models and assess uncertainty and interpretation | 31 Jul · approve claims, limitations and deviations | 15 Aug · submit Paper 3, assemble Chapters 6–8 | #507–510 |
| S6 · Fall 2028 | Reproduce the package and complete defense preparation | 15 Sep · committee draft, October rehearsal, 15 Nov defense target | 10 Dec · target deposit, revisions and release | #511–514 |

Dates are planning targets. Track submission, peer review, acceptance and publication as separate events. Confirm official defense and deposit deadlines with the graduate school in S1 and again before S6.

## From the preview to Paper 1

[Research Preview work plan and acceptance checks](RESEARCH_PREVIEW_2027-04-30.md) · [Paper 1 manuscript](../../papers/PAPER_1_BRCA.md)

Start writing in December 2026 with the motivation and literature review. Define the hypotheses in February 2027 and document the cohort, preprocessing and methods in March–May.

**30 April · Supervisor demo.** Run the BRCA pipeline on eligible data and compare elastic net with a fixed neural network. Use a research dashboard to show aggregate development results, including ROC curves and confusion matrices when appropriate. Export the figures and tables and provide instructions to repeat the demo.

**31 July · Benchmark demo.** Compare genuine pathways (D) with rewired networks (C) under matched sparsity and search budgets. Report the paired difference and uncertainty even if the benefit is zero. Use the June–July results and July–August discussion for the 15 August draft. Reserve the independent test set for the planned evaluation.

## Implementation sequence

1. [Research integrity and code remediation](RESEARCH_INTEGRITY.md) governs endpoint validation, leakage, split integrity, smoke isolation, failure behavior and CI.
2. [Shared framework decision](SHARED_FRAMEWORK.md) covers the five independent models. Breast cancer is the anchor. Rheumatoid arthritis, Alzheimer’s disease, type 2 diabetes and provisional Parkinson’s disease complete the target. Epigenetic aging is an auxiliary benchmark.
3. [Adaptive search](ADAPTIVE_SEARCH.md) specifies A classical, B unconstrained dense, C matched randomized sparse, D hard biological and E adaptive biological. Compare E against D and D against C. Include an adaptive randomized control.
4. [Completion and contingency plan](COMPLETION_CRITERIA.md) defines what can be cut and who can approve changes. Proceed on methodological readiness, including after a null result.
5. [Dissertation draft](../dissertation/DISSERTATION_DRAFT.md) links methods, evidence and publications.

## Starting evidence and history

The 2026 Docker demonstrations exercised BRCA, RA and epigenetic aging. The BRCA discovery run found seven candidate cases and no accepted serial pairs. Use static baseline measurements. An optional longitudinal experiment requires genuine collection dates, eligible repeats and its own protocol.

The [numbered 2026 issue plans](archive/README.md) preserve previous proposals and engineering history. They impose no current requirements. GitHub issues #376–377, #421–447 and #460–486 were superseded by #491–514. Keep closed discussions and the dated changelog for provenance.
