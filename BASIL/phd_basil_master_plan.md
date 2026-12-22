# Adaptive biological constraints for neural architecture search

> [Seven permanent roles](docs/agents/INVESTIGATOR_GUIDE.md) · [Operational workstreams](docs/agents/WORKSTREAMS.md). Agent 04 coordinates engineering and 07 coordinates approval evidence. STREAM-A-01 and STREAM-B-01 are operational priorities, separate from research milestones A1–E5. Only applicable human authorities can approve research.

## Core Objective

Learn how much pathway structure to retain under a fixed search budget. Test whether adaptation improves prediction over a fixed biological prior, and whether genuine pathway membership contributes beyond matched sparsity. Train five independent disease models using one experimental framework.

## Research protocol

**BASIL** — Biologically Adaptive Search and Informed Learning. **Schedule** — Spring 2027 through Fall 2028. The 2026 acquisition demos and matching work are preliminary engineering evidence. The schedule below covers six semesters of research. All publication dates are submission targets. Acceptance, publication and institutional deadlines are outside this schedule.

[Visual timeline](phd_basil_timeline_dashboard.html) · [Roadmap](docs/plans/ROADMAP.md) · [Dissertation draft](docs/dissertation/DISSERTATION_DRAFT.md)

| Track | Comparison | Question |
|---|---|---|
| A | Classical models including elastic net and tree ensembles | Is neural search justified? |
| B | Unconstrained dense NAS | What does a standard search achieve? |
| C | Degree-matched randomized sparse NAS | What does sparsity alone contribute? |
| D | Strict pathway-constrained NAS | Does biological membership add value beyond C? |
| E | Adaptive biological NAS | Does learning how much prior structure to retain improve on D? |

**Primary contribution.** Track E searches retention under an explicit edge budget. Compare E with D on a prespecified predictive metric for each disease. Use D versus C to test biological information, E versus an adaptive randomized prior to control tuning flexibility, and fixed networks to isolate the benefit of search. Report uncertainty, calibration, learning curves, search cost, memory and interpretation stability separately. A null result remains a valid result.

**Five studies.** Start with breast cancer (BRCA), then the next eligible cohort. Target rheumatoid arthritis, Alzheimer’s disease, type 2 diabetes and provisionally Parkinson’s disease alongside BRCA. Epigenetic aging remains auxiliary. Select one valid endpoint and assay per disease before adding modalities. No cross-disease pooling of fitted models. Five is the target. Two or three rigorous studies require a documented committee exception.

**Evaluation.** Group people before fitting transformations. Never use later follow-up, synthetic substitutions or target components as baseline predictors. Select architectures within development folds only. A single final test or a prospectively specified nested design supports evaluation. Neither cohort expansion nor graduation depends on the winner. Serial molecular data, temporal networks, multi-task heads, distributed compute and clinical dashboards are optional extensions.

**Reading the schedule.** Q1, Q2 and Q3 are parser keys for Spring, Summer and Fall. Each heading identifies the actual semester. Each task has a concrete deliverable and maps to one issue. [Integrity](docs/plans/RESEARCH_INTEGRITY.md) · [Algorithm](docs/plans/ADAPTIVE_SEARCH.md) · [Framework decision](docs/plans/SHARED_FRAMEWORK.md) · [Completion criteria](docs/plans/COMPLETION_CRITERIA.md)

## Year 1: Feasibility, controls and algorithm design

### Q1 Spring 2027: S1 · Evidence and eligibility

**Phase:** 1 | **Goal:** Demonstrate BASIL v0.1 on 30 April 2027. Show how two models predict a breast cancer (BRCA) endpoint using only information available at baseline.

#### Step 1: Research

* Define the endpoints and the gap in prior work
  * Contrast BioNAS, AMBER, P-NET and the 2026 sparsity benchmark. For each disease specify the index date, outcome, prediction window, assay, unit of analysis and data rights.
  * Deliverable — Literature matrix and five endpoint cards with unique patient counts, class balance, missingness, sites and exclusions.

#### Step 2: Code development

* Build a leakage-safe BRCA baseline
  * Separate smoke from research, validate stage fields, group by patient before fitting transformations and exclude future outcomes. Train elastic net and a fixed MLP on development folds.
  * Use eligible BRCA data for a repeatable supervisor demo. Run preprocessing and feature selection inside each training fold, then compare both models on the same validation patients. Keep the independent test set sealed.
  * Show aggregate development metrics on a research dashboard. Include ROC curves and confusion matrices where appropriate for the endpoint. Export figures and tables for Paper 1.
  * Deliverable — 30 April 2027 · BASIL v0.1 research preview with an executable BRCA pipeline, dashboard, demo instructions, split manifest, feature allowlist and passing leakage and label tests.

#### Step 3: Decision

* Decide whether the five cohorts and shared framework are viable
  * By 30 April 2027 review ADNI and KORA access, RA cohort size and Parkinson’s candidates. Approve a single-assay starting point and independent adapters. Record fallback cohorts and minimum useful precision.
  * Deliverable — Signed decision record with primary endpoint, metric, cohort alternatives and independent test policy for each study.

#### Step 4: Publication and writing

* Draft the proposal and preregister the comparisons
  * Start Paper 1 in December 2026. Draft the introduction and motivation through January 2027, review the literature in January–February and state the questions and hypotheses in February.
  * In March–April describe the cohort, exclusions and preprocessing. In April–May draft the methods and check the split and feature rules against the preview. Label initial baseline results as exploratory.
  * By 15 May 2027 circulate the proposal, Chapters 1–2 and an analysis protocol. Define the primary E versus D contrast and D versus C control before tuning.
  * Deliverable — 15 May 2027 · Feasibility review with initial BRCA results, draft Paper 1 methods and a dated protocol covering effect margins, power or precision rationale, seeds, budget and stopping rules.

### Q2 Summer 2027: S2 · The BRCA benchmark

**Phase:** 1 | **Goal:** Demonstrate the BRCA benchmark by 31 July 2027. Does biological pathway membership improve prediction beyond matched sparsity?

#### Step 1: Research

* Design structural controls for the biological prior
  * Version a gene-to-pathway mapping, resolve ambiguous identifiers, audit coverage and compare real and rewired graphs. Include fixed dense and fixed biological baselines to isolate the effect of search.
  * Deliverable — Prior manifest, coverage report and checks for degree preservation, edge counts and information leakage.

#### Step 2: Code development

* Implement and benchmark Tracks A through D
  * Build classical models, dense NAS, rewired sparse NAS and strict biological NAS on identical folds. Profile memory, runtime, trial failures and best validation performance at fixed compute checkpoints.
  * Deliverable — Reproducible BRCA comparison, paired predictions on development folds and compute ledger.

#### Step 3: Decision

* Freeze the search budget and judge readiness
  * By 31 July 2027 demonstrate Tracks A–D. Show the paired difference and uncertainty across seeds for genuine pathways (D) versus degree-matched rewired networks (C) under equal search budgets.
  * Advance when splits, graph controls and budgets are reproducible even if the estimated benefit is zero. Fix invalid comparisons before scaling.
  * Deliverable — 31 July 2027 · Reproducible benchmark demo, D versus C estimates with uncertainty, budget decision and replication checklist for the second disease.

#### Step 4: Publication and writing

* Prepare Paper 1 on biological knowledge and sparsity
  * Working title — Does Biological Knowledge Improve Neural Architecture Search? A Controlled Benchmark of Pathway-Constrained and Sparse Neural Networks in Breast Cancer.
  * In June–July write the results and prepare figures from the paired comparisons. In July–August discuss what the controls establish, limitations and conclusions, including a possible null result.
  * By 15 August 2027 circulate a manuscript on the BRCA benchmark, distinguishing exploratory estimates from the planned independent evaluation. Draft Chapters 3–4.
  * Deliverable — 15 August 2027 · Internal Paper 1 draft with baseline tables, figures, statistical analysis, ablations and threats to validity.

### Q3 Fall 2027: S3 · Adaptive constraints

**Phase:** 2 | **Goal:** Demonstrate a reproducible algorithm that learns how much pathway structure to retain.

#### Step 1: Research

* Formalize the adaptive search objective
  * Specify feasible graphs, prior retention, complexity, constraint violations and convergence diagnostics. Distinguish learned retention from selecting a fixed mask with more tuning.
  * Deliverable — Algorithm specification, complexity analysis and falsifiable predictions for low-data regimes.

#### Step 2: Code development

* Implement Track E and replicate on a second disease
  * Search the retention setting inside development folds, train each candidate independently and test boundary cases. Run A–E on BRCA and the next eligible disease with matched adaptive randomized controls.
  * Deliverable — Versioned implementation, invariant tests, two independent model records and budget-matched learning curves.

#### Step 3: Decision

* Review the algorithm and data access with the committee
  * By 31 October 2027 inspect stability, extra tuning cost, null findings and remaining access gaps. Freeze the algorithm or document revisions before cross-disease evaluation.
  * Deliverable — Protocol amendment log, decision on remaining cohorts and contingency request if needed.

#### Step 4: Publication and writing

* Submit Paper 1 and draft the methods paper
  * From August through October 2027 collect internal feedback, reproduce the tables and figures from the benchmark and revise the manuscript and supplement.
  * Target 15 November 2027 for submission of the BRCA benchmark using nested development estimates. Document remaining limitations. Draft Chapter 5 and Paper 2 on adaptive constraints.
  * Deliverable — 15 November 2027 · Paper 1 submission record or documented delay, reproducible benchmark supplement and methods draft.

## Year 2: Replication, evaluation and defense

### Q1 Spring 2028: S4 · Five independent models

**Phase:** 3 | **Goal:** Apply one frozen search protocol independently across the five disease studies.

#### Step 1: Research

* Test transfer of the protocol across diseases
  * Compare assay coverage, pathology definitions, prevalence, sample size and site effects. Predefine within-study comparisons and sensitivity analyses for tissue and batch effects.
  * Deliverable — Cross-disease comparability table and study-specific confounder checks.

#### Step 2: Code development

* Complete five isolated A–E training runs
  * Finish adapters for breast cancer, rheumatoid arthritis, Alzheimer’s disease, type 2 diabetes and provisional Parkinson’s disease. Keep weights, transformations, search histories and outputs independent.
  * Deliverable — Five target training reports, fitted configurations and separate manifests for every approved study.

#### Step 3: Decision

* Approve scope and lock model selection
  * By 31 March 2028 verify cohort eligibility and independent evaluation readiness. If fewer than five are feasible, document alternatives and obtain written committee approval for any reduction before proceeding.
  * Deliverable — Scope decision, signed cohort list, frozen configurations and a test-access log with no premature evaluations.

#### Step 4: Publication and writing

* Submit Paper 2 on adaptive biological constraints
  * Target 15 April 2028 for the algorithm paper using development experiments and sensitivity analyses. Document adaptive versus fixed and randomized comparisons. Draft Chapter 6.
  * Deliverable — Paper 2 submission record or revised date, methods supplement and cross-disease chapter draft.

### Q2 Summer 2028: S5 · Frozen evaluation

**Phase:** 3 | **Goal:** Quantify predictive benefit, search cost and uncertainty on unseen participants.

#### Step 1: Research

* Evaluate robustness and interpretation
  * Prespecify learning-curve fractions, attribution stability and clinically relevant subgroup checks where precision permits. Use independent evidence for biological interpretation and avoid causal claims.
  * Deliverable — Analysis scripts, subgroup eligibility rules and negative-control checklist finalized before opening tests.

#### Step 2: Code development

* Run the locked evaluation once per approved study
  * Evaluate frozen A–E models on held-out patients or use the prespecified nested protocol for small cohorts. Compute paired uncertainty, calibration, discrimination, runtime and memory. Archive predictions under applicable access controls.
  * Deliverable — Auditable evaluation logs, confidence intervals, effect sizes and publication-ready results tables.

#### Step 3: Decision

* Decide which claims the evidence supports
  * By 31 July 2028 review missing data, multiplicity, uncertainty, disagreements across cohorts and deviations. Preserve null and adverse findings. Do not reopen model selection after test access.
  * Deliverable — Signed claims matrix linking each conclusion to evidence, uncertainty and limitations.

#### Step 4: Publication and writing

* Submit Paper 3 and assemble the dissertation
  * Target 15 August 2028 for the cross-disease analysis. Report only eligible studies, document any scope reduction and complete Chapters 6–8.
  * Deliverable — Submission record or dated revision plan, final figures and a full draft ready for review.

### Q3 Fall 2028: S6 · Defense and release

**Phase:** 4 | **Goal:** Defend the contribution and leave a reproducible, appropriately licensed research record.

#### Step 1: Research

* Synthesize findings and limitations
  * Explain when adaptation helped, failed or remained uncertain. Separate architecture effects from cohort and assay differences. Reconcile all research questions with the evidence.
  * Deliverable — Completed Chapters 8–9, abstract and explicit contribution and limitation statements.

#### Step 2: Code development

* Reproduce the package from a clean environment
  * Verify documented commands, tests, synthetic fixtures, experiment manifests and figure generation. Check licensing and remove restricted data from distributable artifacts.
  * Deliverable — Versioned software release candidate, reproducibility report and approved artifact inventory.

#### Step 3: Decision

* Complete the committee review and defense
  * Circulate the full draft by 15 September 2028, hold a mock defense in October and target 15 November 2028 for defense subject to graduate school deadlines.
  * Deliverable — Committee feedback log, defense slides, examination outcome and correction checklist.

#### Step 4: Publication and writing

* File the dissertation and update the publication record
  * Target 10 December 2028 for final corrections and deposit. Track reviewer responses, manuscript versions and permitted public artifacts. Confirm official deadlines separately.
  * Deliverable — Deposit receipt when available, release tag and publication register distinguishing submitted, accepted and published work.
