# Adaptive biological constraints for neural architecture search in disease prediction

**Computer Science doctoral dissertation · Working draft**

Adam Cankaya · Florida Atlantic University, College of Engineering and Computer Science · BASIL (Biologically Adaptive Search and Informed Learning) ? [Supervisor and committee] · Target defense November 2028

## Abstract

Pathway-constrained neural networks encode prior knowledge about relationships between genes and biological processes. Their connectivity also limits model capacity. This dissertation asks how much of a pathway prior a search algorithm should retain and whether an observed advantage can be attributed to biological information after accounting for sparsity and tuning effort. The proposed method selects the strength of the constraint within a bounded search. A shared protocol trains independent disease-specific models and compares them with classical, dense, randomized sparse and strictly constrained alternatives. The study will assess generalization, sample efficiency, measured computational costs and stability of interpretations.

[After evaluation, insert the included cohorts, prespecified primary effects with uncertainty, limitations and the conclusion that follows from those effects.]

## Front matter

- Approval page, declaration of original work and acknowledgments
- Table of contents, figures, tables, acronyms and notation
- Publications, contributions, coauthor roles, permissions and appropriate disclosures

# Chapter 1. Introduction

## 1.1 Motivation and problem statement

A pathway mask changes both which features communicate and how many connections can be learned. A dense baseline alone cannot distinguish these effects. The central problem is to decide how much biological structure to retain while allowing the search to deviate from incomplete or irrelevant prior knowledge.

## 1.2 Research questions

1. Under matched budgets, does adaptive search improve on strict biological constraints?
2. Does a real pathway prior outperform a structurally matched randomized prior?
3. How do predictive performance and computational cost vary with sample size and search budget?
4. How consistently do the findings replicate across independent diseases and assays?
5. Are attributions stable across seeds and supported by independent evidence?

## 1.3 Proposed contributions and limits

Specify the adaptive search algorithm, release a reproducible comparison protocol and characterize the conditions under which constraints help. Limit claims to the observed cohorts and tasks. Disease association and model attribution cannot establish a causal mechanism.

# Chapter 2. Literature review

## 2.1 Architecture search and constrained optimization
Compare candidate representations, validation objectives, resource allocation and selection bias. Position the contribution against [BioNAS](https://arxiv.org/abs/1909.00337) and [AMBER](https://www.nature.com/articles/s42256-021-00316-z).

## 2.2 Pathway-informed neural networks
Review connectivity, biological coverage and pathway hierarchies using [P-NET](https://www.nature.com/articles/s41586-021-03922-4) and [visible neural networks for multi-omics](https://pmc.ncbi.nlm.nih.gov/articles/PMC12310660/).

## 2.3 Sparsity as an alternative explanation
Use the [2026 randomized-prior benchmark](https://pubmed.ncbi.nlm.nih.gov/42561153/) to motivate structural controls. Document where adaptive search, resource matching and learning curves extend prior work. Update the novelty assessment before submission.

# Chapter 3. Experimental framework

## 3.1 Study population and eligibility
Report access agreements, eligibility flow, unique participants, outcome counts, assay coverage, prediction time and missingness. Record the actual decision on cohort scope.

## 3.2 Independent adapters and common protocol
Describe the [framework decision](../plans/SHARED_FRAMEWORK.md), separate fitted state and manifests. Include a data-flow diagram from raw assay to frozen prediction.

## 3.3 Leakage prevention and reproducibility
Specify patient grouping, training-only transformations, label exclusions, missingness checks, site effects, fixed seeds and test-access records. Document the [integrity checks](../plans/RESEARCH_INTEGRITY.md).

## 3.4 Outcomes and statistical analysis
Define one primary endpoint, metric, direction and meaningful effect margin per disease. Prespecify paired inference at the patient level, multiplicity handling, calibration, exploratory subgroups and small-cohort alternatives.

# Chapter 4. Biological knowledge and sparse controls

## 4.1 Track A — Classical models
Report tuned linear and tree baselines with identical input eligibility.

## 4.2 Track B — Unconstrained dense NAS
Describe search operators, compute limits and fixed dense ablation.

## 4.3 Track C — Matched randomized sparse NAS
Report rewiring invariants, randomization diagnostics, repeated draws and connectivity coverage.

## 4.4 Track D — Hard biological NAS
Document annotation versions, feature mapping, fixed biological network and permitted search operations.

## 4.5 BRCA development benchmark
[Table 4.1 · D versus C, D versus B and fixed versus searched models. Include uncertainty, active parameters, measured compute and validation design. Reserve untouched final tests for Chapter 6.]

# Chapter 5. Track E — Adaptive biological constraints

## 5.1 Formal objective and admissible graph family
Define biological retention, edge budget, graph validity and constrained objective. Establish which fixed and randomized cases are reachable.

## 5.2 Search algorithm and complexity
Provide pseudocode, sensitivity to the prior, stopping criteria and asymptotic costs following the [algorithm plan](../plans/ADAPTIVE_SEARCH.md). Document failure and tie handling.

## 5.3 Ablations and falsification tests
Compare E with D, an adaptive randomized prior and fixed retention values. Evaluate sensitivity to noisy annotations, training size and search effort.

## 5.4 Algorithm evaluation
[Figure 5.1 · Best validation utility versus cumulative compute. Table 5.1 · Retention, uncertainty, failures and cost across seeds.]

# Chapter 6. Five independent disease models

For each study report the chosen cohort, index time, endpoint justification, eligible predictors, exclusions, patient counts, competing models, paired contrasts and uncertainty. Replace candidate descriptions with verified inclusion decisions. Report unavailable studies transparently.

## 6.1 Model 1 — Breast cancer
TCGA-BRCA is the development anchor. Distinguish tissue classification, pathological stage and prognosis. Use the prespecified endpoint only.

## 6.2 Model 2 — Rheumatoid arthritis
Assess whether assay availability, study identity, treatment or tissue explains performance. Keep phenotype and severity sources separate unless harmonization is justified.

## 6.3 Model 3 — Alzheimer’s disease
Document ADNI access, visit anchoring and diagnosis definitions. Exclude inputs used to define the target.

## 6.4 Model 4 — Type 2 diabetes
Record KORA eligibility or approved alternatives. Separate prevalent disease classification from future onset and exclude post-index information.

## 6.5 Model 5 — Parkinson’s disease, provisional
Evaluate blood methylation candidates, subject overlap, assay artifacts and relevant covariates before locking the dataset. Record the decision even if the study is replaced.

## 6.6 Cross-disease synthesis
[Table 6.1 · Within-disease E minus D and D minus C estimates with paired intervals and direction of benefit. Compare standardized effects only when defensible. Do not pool incompatible metrics.]

# Chapter 7. Interpretability and efficiency

## 7.1 Learning curves and compute
Report runtime, device, active connections, peak memory and performance at common checkpoints. Separate search costs from inference costs.

## 7.2 Attribution stability and independent validation
Assess rank agreement and perturbation behavior across folds and seeds. Distinguish externally corroborated associations from annotations already encoded in the prior.

# Chapter 8. Discussion

## 8.1 Answers to the research questions
[For each question record the estimate, uncertainty, alternative explanations and strongest conclusion supported. Include null results.]

## 8.2 Threats to validity
Discuss site, treatment, demographic composition, missingness, incomplete annotations, resource constraints, selection effects and incomplete cohort coverage.

## 8.3 Responsible release and limitations
Document privacy, licensing, representation and potential harm from interpreting retrospective benchmarks as clinical evidence.

# Chapter 9. Conclusions and future work

## 9.1 Contribution to Computer Science
[State the original contribution and limits of generality after reviewing all experiments.]

## 9.2 Extensions
Consider external validation, additional priors and optional longitudinal modeling only with genuinely repeated assays. Keep epigenetic aging separate from the five pathology studies.

## References and appendices

A. Bibliography and literature search record

B. Cohort cards, governance decisions and exclusions

C. Search spaces, graph checks, manifests and software versions

D. Full comparison tables, sensitivity analyses and negative results

E. Protocol amendments, approved scope changes and reproduction instructions

## Writing and manuscript register

| Output | Target | Actual submission | Acceptance / publication |
|---|---|---|---|
| BRCA sparse controls, Chapters 3–4 | 15 Nov 2027 | Pending | Pending |
| Adaptive algorithm, Chapter 5 | 15 Apr 2028 | Pending | Pending |
| Cross-disease study, Chapters 6–8 | 15 Aug 2028 | Pending | Pending |
| Committee draft | 15 Sep 2028 | Pending | — |
| Defense and final deposit | 15 Nov and 10 Dec 2028 | Pending | — |
