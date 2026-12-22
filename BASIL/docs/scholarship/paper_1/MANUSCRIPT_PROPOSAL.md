# Paper 1 proposed revision

## Working title

**Does biological pathway structure improve neural prediction beyond sparsity? A matched benchmark on TCGA-BRCA**

This is a proposal for the current retrospective BRCA benchmark. It does not report completed research results. The 30 April 2027 preview is exploratory and development-only. The endpoint, assay, eligible cohort, partition, and scores remain subject to audit and approval.

**Protocol proposal.** April is a baseline preview. The later matched search benchmark requires separate approval. No patient experiment or outcome is reported.

## Abstract framework

**Background.** Pathway-informed neural networks encode prior biological relationships in their connectivity. A predictive advantage could reflect useful pathway organization, reduced connectivity, or differences in search and tuning. **Objective.** For retrospective characterization of recorded AJCC 7 nodal status from TCGA-BRCA primary tumor expression, estimate the difference between pathway-constrained and degree-matched randomized networks under shared patient partitions and computational budgets. **Methods.** After an endpoint and assay audit, fit all preprocessing and feature selection within training folds. Compare pathway-constrained and randomized-graph models, with prespecified conventional, fixed-network, and dense-search comparators. Select the primary metric and analysis before inspecting comparative outcomes. Report paired differences with uncertainty, calibration, failures, and compute. Reserve the independent test set for the protocol-defined final evaluation after development decisions are frozen. **Results.** [Insert audited participant flow, endpoint prevalence, primary paired estimate and uncertainty, calibration, compute, and test result only after separate authorization for final evaluation and release. P0 currently blocks access and release. State null, adverse, and inconclusive findings.] **Conclusions.** [Interpret only the observed benchmark and its limits. Do not infer clinical utility or generality from one retrospective cohort.]

## 1. Introduction

High-dimensional molecular prediction can involve many candidate measurements relative to the number of independent participants. In this setting, feature selection and model choice performed before cross-validation can bias performance estimates [@Ambroise2002; @Varma2006; @Vabalas2019]. Regularized linear models therefore provide important comparators, while neural models test whether nonlinear representation helps under the same data and evaluation design [@Zou2005].

Biological pathway annotations provide prior structure for connecting molecular features to intermediate representations. Such structure can reduce the set of allowed connections, making predictive interpretation difficult when an unconstrained network is the only comparator. This study asks whether pathway organization improves prediction beyond a graph control that preserves relevant node-degree properties and beyond strong conventional baselines. It does not treat biological plausibility as evidence of predictive benefit.

The initial BRCA preview compares elastic net with a fixed multilayer perceptron as an engineering and benchmark feasibility milestone. That comparison does not test the dissertation’s future adaptive architecture-search hypothesis. Paper 1’s primary scientific contrast is pathway-constrained versus degree-matched randomized connectivity, conditional on a defensible endpoint and data audit. The planned benchmark uses TCGA-BRCA, a retrospective resource whose analysis unit, assay, outcome timing, and eligibility must be documented from the actual source records [@TCGA2012].

**Objective.** Estimate the paired difference in prespecified predictive performance between pathway-informed and degree-matched randomized network designs on eligible BRCA participants. Secondary aims compare these methods with prespecified conventional and neural baselines, and describe calibration, uncertainty, compute, and failure rates.

## 2. Related work and research gap

Prior biologically informed neural methods show that biological knowledge can shape network architectures and support molecular prediction. Automated genomic design [@AMBER] and pathway networks [@Elmarakeby2021] establish architectural precedents. Structural randomization can preserve predictive performance [@Caranzano2026], motivating a test with matched degree, search cost and selection opportunity. Their results motivate testing biological priors while leaving a design question for this benchmark: what predictive contribution is attributable to pathway membership when graph size or degree and tuning budget are controlled? This is an empirical question. A literature review cannot establish that no prior method has answered it; the final novelty claim requires a documented search and direct comparison with the closest work.

Conventional regularization is a necessary point of comparison in small-sample, high-dimensional settings. Feature screening must occur within each training partition, and validation-based model choice must be included in the reported evaluation design [@Ambroise2002; @Varma2006]. Repeated seeds are algorithmic repetitions, not additional independent patients. Paper 1 will distinguish uncertainty over participants from variation induced by training randomness and will avoid treating folds or seeds as independent biological replicates.

## 3. Dataset and endpoint rationale

TCGA-BRCA is considered because it offers molecular and clinical data for a defined retrospective cancer cohort and is the current project’s approved preview focus [@TCGA2012]. This rationale does not itself establish that any proposed endpoint is usable. Before outcome modelling, record the source and version of each file, assay, identifiers, index time, clinical label source, eligibility rules, missingness, class counts, permissions, and participant-level exclusions in an endpoint card and cohort flow.

The reference label must have a clinically interpretable definition. Verify availability of every predictor at the declared archival index and exclude target components and later information from the feature set. For nodal status characterization, verify source fields, specimen-to-participant linkage, timing, missingness, and whether the label refers to pathology at diagnosis or another assessment. Do not collapse unknown or unsupported labels into a negative or early-stage class. If the endpoint or assay audit fails, revise or stop the benchmark and document the reason before outcome-driven model selection.

### Proposed classification and its limits

Use one eligible primary tumor STAR expression profile per participant and the recorded diagnosis-level pathologic N field. The proposed mapping places listed pN0 variants, including isolated tumor cells and molecular positivity, in the first class. The second class spans pN1–3 including pN1mi. Retain NX as unknown and exclude it from binary scoring. Require pathology review of the mapping and treatment history, including post-treatment ambiguity. Never infer status from overall stage. Prohibit stage components, therapy, nodal measurements, future information and identifiers as inputs. Preserve missing timing as unknown.

This classification uses an archived specimen when its expression is available. It does not estimate risk before staging. If pre-staging availability is required, this design must stop. Published expression-only findings suggest potentially weak discrimination [@Dalton2025]. Combined clinical and expression estimates [@Dihge2019] have a different feature boundary. Shared TCGA provenance also precludes assuming independent replication. See the [source appraisal](../literature/APPRAISAL.md).

## 4. Methods framework

### 4.1 Cohort, partitions, and preprocessing

The participant is the independent analysis unit. Group all specimens and repeated records from one participant before splitting. Keep the final independent test participants sealed from feature selection, architecture search, tuning, threshold choice, and investigator-facing comparative feedback. Within development data, use the patient-grouped fold contract only after approval and freeze. Fit imputation, scaling, filtering, feature selection, and any learned transformation on each training fold only, then apply the fitted transformation to that fold’s validation participants. Report the exact sample counts and exclusions at each stage.

### 4.2 Comparators and primary contrast

Prespecify the primary pathway-constrained design and its graph construction, annotation release, identifier mapping, coverage, and treatment of unmapped genes. Construct the randomized control using a documented procedure that preserves the chosen degree properties. Use identical participant folds, eligible input features, search and tuning budget, stopping rules, and evaluation code for both primary arms. Include elastic net, a fixed MLP, and relevant dense or unconstrained neural search comparators as secondary benchmarks when contracts and compute permit. Specify hyperparameter selection without access to final test outcomes. Record unsuccessful runs and resource use.

The exact primary metric, positive class, threshold policy, and uncertainty estimator require approval before comparative results are examined. For threshold-independent discrimination, a candidate is ROC AUC; for imbalanced outcomes, precision-recall summaries may be informative. Report calibration and threshold-dependent confusion counts with denominators. Do not choose the primary metric after observing which favors a method.

### 4.3 Statistical evaluation

Compute paired predictions on the same validation participants. Estimate the prespecified between-arm difference with uncertainty at the participant level and state what sources of variation the interval represents. Summarize fold-specific estimates and training-seed variability separately. Predefine treatment of undefined metrics, failed runs, class-imbalanced folds, and multiplicity across secondary comparisons. Do not treat repeated predictions, folds, or seeds as independent participants. The final test is evaluated once under the frozen protocol, with any deviation disclosed. Follow the project’s Agent 5 independent review of estimands, uncertainty, power or precision, and interpretation.

For the preview, the provisional order is pN0 then pN1–3, with the second column positive at or above 0.50. Report pooled out-of-fold AUROC by seed, average precision with prevalence, sensitivity, specificity, balanced accuracy, positive predictive value, Brier score, calibration and labeled confusion counts where supported. Report undefined denominators explicitly. Compare the fixed MLP minus elastic net on identical participants. A paired fixed-score interval conditions on existing fits and omits repartitioning, refitting and model selection.

Pooled ranks include comparisons between different fits [@Parker2007]. A proposed diagnostic weights fold AUROCs by positive times negative support within each fold. Prespecify whether to report it and flag reversals. Do not switch primary measures after inspecting results. The later D minus C comparison requires its own approved metric, meaningful difference, uncertainty including graph variability and treatment of multiple comparisons.

### 4.4 Integrity, reproducibility, and reporting

The analysis will follow the current P0 research-integrity amendment and project endpoint, data, split, evaluation, and release contracts. Smoke fixtures, synthetic labels, and demonstration metrics must be clearly isolated from approved research data and results. Preserve private lineage and split artifacts under project access controls. Public outputs contain only vetted aggregates. Any unauthorized data access, test-set exposure, fallback label generation, patient overlap, or mismatch between declared and actual label source invalidates the affected run until reviewed.

Report the endpoint protocol, cohort flow, assay and feature provenance, partitions, preprocessing boundaries, model and search configurations, random seeds, environment, code revision, metrics, uncertainty, failures, and deviations. Use TRIPOD+AI as a reporting aid where applicable, while stating that this retrospective benchmark does not establish clinical readiness [@Collins2024]. Reproduction instructions must point to a versioned environment and authorized data access route. Do not redistribute restricted full text or participant records.

## 5. Results and discussion structure

1. **Eligibility and cohort** — [Insert audited flow, participant and specimen counts, class distribution, exclusions, missingness, and assay coverage.]
2. **Protocol and integrity checks** — [Document contract version, patient overlap checks, leakage-negative tests, sealed-test status, and independent reproduction evidence.]
3. **Primary comparison** — [Insert paired primary estimate, interval, denominator, and prespecified interpretation.]
4. **Secondary baselines and sensitivity** — [Insert prespecified comparator and sensitivity results, correcting for multiplicity as planned.]
5. **Calibration and operational cost** — [Insert calibration, failures, runtime and resource use.]
6. **Interpretation** — [Discuss whether results support, weaken, or leave unresolved the pathway-structure hypothesis.]

All result fields remain placeholders until approved data experiments produce traceable artifacts. No synthetic demonstration values belong in these sections.

## 6. Limitations and threats to validity

The single-cohort retrospective design may limit transportability across institutions, assays, populations, disease settings, and endpoint definitions. TCGA data availability and retrospective sampling do not establish prospective prediction or clinical utility. Small participant counts relative to feature dimension may make estimates unstable. Annotation coverage and gene mapping can change the effective feature and architecture space. Degree-matched randomization controls selected graph properties but cannot isolate every distinction between biological and arbitrary structure. Search-budget equivalence depends on auditable accounting and comparable stopping rules. Internal folds do not replace external validation. Calibration and discrimination estimates may be imprecise, especially with limited events. Protocol deviations, missingness, selection, and unobserved confounding can affect conclusions.

## 7. Reproducibility and data statement framework

**Data and access.** [Name the exact GDC resource, release or query, access date, applicable authorization and terms, and permitted sharing.] **Code.** [Provide reviewed repository commit and archived release if available, environment specification, and reproduction command.] **Artifacts.** [Identify safe manifests, aggregate outputs, and unavailable restricted artifacts.] **Ethics.** [Report institutional determination and applicable review or exemption only after verified.] **Protocol.** [Link versioned endpoint, partition, search, and evaluation contracts and describe deviations.] The manuscript must not imply independent reproduction until the recorded verification has occurred.

See the [integration map](../MANUSCRIPT_INTEGRATION_MAP.md), [reporting checks](../REPORTING_STANDARDS.md) and [reviewed project revisions](../README.md).
