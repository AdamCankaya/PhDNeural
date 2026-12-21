# Does biological pathway structure improve neural prediction beyond sparsity?

*A matched benchmark on TCGA breast cancer · Paper 1 working draft*

**Protocol draft** · The [30 April 2027 Research Preview](../docs/plans/RESEARCH_PREVIEW_2027-04-30.md) covers exploratory baseline models. Cohort, endpoint, assay and results await the data audit and analysis. The full benchmark draft is due 15 August 2027, with submission targeted for 15 November 2027.

## Abstract

Pathway annotations can guide the design of neural networks for molecular prediction. They also reduce the number of connections a network can use. How much of any predictive gain comes from connecting genes to their annotated pathways? We propose a matched benchmark on breast cancer data from The Cancer Genome Atlas (TCGA-BRCA). An audit of open clinical and molecular records will establish whether a single baseline assay and endpoint support a patient-level comparison. We will compare networks constrained by pathway membership with randomized networks that preserve the degree of each gene and pathway node. Both searches will use the same patient partitions and computational budget. Classical models, dense neural search and fixed networks will provide additional comparisons. We will fit preprocessing within training folds and keep an independent test set sealed during development. The primary estimate will be the paired difference in predictive performance between the pathway and randomized networks. We will report uncertainty, calibration and computational cost, including when the estimate is inconclusive or favors the randomized control.

## 1. Introduction

Molecular measurements can represent thousands of candidate predictors for a modest number of participants. Neural networks can learn nonlinear relationships, while pathway annotations offer a biologically motivated structure for connecting input features to intermediate representations. A central methodological question is whether that structure improves prediction because pathway membership carries useful information, or because a constrained network has fewer connections and a different search space.

The benchmark will address this question in one prespecified breast cancer task. It will first establish whether an eligible TCGA-BRCA endpoint and assay can support a defensible participant-level evaluation. The study will preserve the endpoint and assay decision record so that exclusions, data rights, and limitations can be interpreted alongside model results.

An initial development experiment will compare elastic net with a fixed multilayer perceptron (MLP) on common validation patients. This step tests whether we can reproduce the cohort, predictions and performance estimates. The subsequent comparison of strict pathway constraints with degree-matched randomized connectivity addresses the biological question. A separate study will examine adaptive retention of pathway edges.

## 2. Related work and motivation

[BioNAS](https://arxiv.org/abs/1909.00337) formulates neural architecture search for joint predictive and biological objectives. [AMBER](https://www.nature.com/articles/s42256-021-00316-z) provides an automated framework for designing neural networks in genomics. [P-NET](https://www.nature.com/articles/s41586-021-03922-4) demonstrates a biologically informed network applied to prostate cancer discovery. These works motivate using biological structure while leaving open how much predictive value comes specifically from pathway membership under a comparable search budget.

A 2026 [benchmark of biologically informed neural networks](https://academic.oup.com/bib/article/27/4/bbag425/8753615) motivates direct comparisons with randomized structures that preserve sparsity. This paper will treat such controls as necessary for interpreting an apparent advantage of a biological network. It will document the pathway release, identifier mapping, retained coverage, graph-construction rules, and randomization procedure used in the experiment.

## 3. Questions and hypotheses

**Primary question.** Does strict pathway-constrained search (track D) improve the prespecified predictive outcome over degree-matched randomized sparse search (track C) on the selected TCGA-BRCA endpoint?

**Primary hypothesis.** We expect the paired difference for D versus C to favor D under the prespecified metric and matched search budget. The hypothesis will be fixed before benchmark tuning. A null or unfavorable difference remains interpretable evidence.

**Secondary questions.** How do classical models (A), unconstrained dense search (B), and a fixed neural baseline compare on identical participant partitions? How do discrimination, calibration, uncertainty, search cost, and interpretation stability vary across methods and seeds?

The exact endpoint, primary metric, direction of the paired contrast, minimum meaningful effect, and uncertainty procedure will be specified in a dated analysis protocol after cohort audit and before comparative tuning. Secondary comparisons and multiplicity handling will be recorded in that protocol.

## 4. Cohort, endpoint, and access

### 4.1 Source audit and eligibility decision

We will audit the [TCGA-BRCA project](https://portal.gdc.cancer.gov/projects/TCGA-BRCA) at the NCI Genomic Data Commons (GDC). The inventory will connect open assay files to specimens, participants and candidate labels. It will record duplicate identifiers, specimen timing, missing values and exclusions. For a candidate pathological stage endpoint, we will distinguish overall stage from the primary tumor category and verify the coding of substages. Unknown or conflicting stage values will be counted separately and excluded from a stage analysis.

One endpoint and one assay will be selected only if the audit establishes their scientific meaning, timing, baseline eligibility, sample overlap, data availability, and a reasonable precision rationale. The endpoint card will identify the population, index time, outcome observation window, prediction horizon where applicable, unit of analysis, permitted covariates, excluded proxies, and any required follow-up. If no defensible endpoint and assay combination is available, the team will document the blocker and evaluate the prespecified eligible alternative before claiming a preview result.

The [GDC access guidance](https://gdc.cancer.gov/access-data/data-access-processes-and-tools) distinguishes open and controlled files. We will verify the access classification and terms of each input and limit the preview to open records. Participant-level outputs and full manifests will remain in authorized storage. The demonstration and accompanying materials will contain only reviewed aggregates.

### 4.2 Population and features

Participant identifiers will define the grouping unit. Specimens and aliquots from the same person will remain together, and we will use a prespecified, outcome-independent rule to choose one eligible baseline specimen per person. Clinical and molecular features will be limited to information available at the declared prediction time. Outcome components, future follow-up, post-index measurements, and direct endpoint proxies will be excluded from inputs. The endpoint-specific allowlist and exclusions will be stored with the versioned contract.

## 5. Methods

### 5.1 April preview pipeline

The preview will provide an executable route from authorized, versioned input data through validation, participant-grouped development splitting, fold-local preprocessing, fitting, evaluation, and artifact export. It will compare elastic net with a fixed multilayer perceptron on identical development folds. The preview will record data provenance, endpoint and feature-contract versions, split assignments or a privacy-preserving split manifest, seeds, software environment, exclusions, model configuration, and output hashes. It will not tune against or expose the independent final test set. Its dashboard will label the results as development evidence from the preview.

### 5.2 Benchmark design

The benchmark will compare four model families. Track A comprises classical estimators, including elastic net and tree-based models. Track B searches dense neural networks. Track C searches randomized sparse networks matched to the degree structure and resource budget of the pathway network. Track D searches networks constrained by a versioned biological pathway prior. We will compare fixed dense and pathway-based networks to help isolate the contribution of architecture search. Adaptive retention of biological edges (track E) belongs to a subsequent study.

We will use the same eligible participants and folds throughout. Before comparing models, we will fix the search space, number of trials, stopping rules, initialization policy, seeds and compute budgets. We will verify that rewiring preserves layer dimensions, edge counts and both sets of node degrees. We will measure the overlap of rewired and original edges and report unsuccessful randomizations. All fitting and selection, including any calibration, will occur inside the training portion of each development fold.

### 5.3 Splitting and preprocessing

The split manifest will assign every specimen from one participant to the same partition before any learned preprocessing. We will reserve an independent test set and restrict the preview to grouped development folds. If the audit finds insufficient support for this design, we will pause the comparison and document the precision and sample-size constraints. A change to nested grouped evaluation would require a prospective protocol amendment before fitting.

Imputation, scaling, filtering, feature ranking, encoding, and other learned transformations will be fit solely using the training portion of each fold. The pipeline will save feature order and transformer provenance. Leakage tests will perturb held-out values and forbidden outcome or future fields, then verify that training transformations and model selection remain unchanged or execution fails with a clear validation error.

### 5.4 Outcomes and analysis

For a binary endpoint, we will report receiver operating characteristic (ROC) curves and area under the curve, precision–recall summaries and confusion matrices at a prespecified operating point. For multiple classes we will report class support and one-versus-rest discrimination where defined. An ordered endpoint would also warrant an error measure sensitive to the distance between classes. We will assess calibration when sample size and predicted probabilities support estimation. The audit will determine the primary metric and any changes needed for another outcome type before fitting.

For the exploratory comparison, we will align out-of-fold predictions by participant and report the MLP minus elastic net difference. For classification, paired bootstrap intervals will describe uncertainty conditional on the fitted development models. We will report variation across seeds separately.

The primary benchmark estimate will be a paired D-minus-C difference on the same participants, with the sign and confidence interval convention stated in advance. Uncertainty will respect participant grouping and the actual evaluation design. Results will show variation across planned seeds and folds, and will distinguish development estimates from final test estimates. Prespecified subgroup analyses will be limited by cohort size and will report denominators and uncertainty. Computation time, memory, number of trials, convergence failures, and interpretation stability will be reported separately from predictive performance.

## 6. Reproducibility and integrity

The released code will support a documented rerun from a clean environment using authorized inputs or non-sensitive fixtures. Each run manifest will identify the code revision, environment, data and endpoint versions, feature allowlist, participant split hash, seed, track, trial budget, fitted artifact provenance, metrics, exclusions, and failure state. Re-running a fixture with the same configuration will be checked for deterministic outputs within a declared numerical tolerance.

Research runs will reject smoke data, synthetic labels, fallback labels, mixed verified and unverified targets, empty cohorts, invalid class composition, duplicate participant overlap, and unreviewed feature maps. Toy NAS and tiny downloader samples may test software contracts. They will not be treated as clinical evidence. The pipeline will retain enough authorized aggregate information to explain cohort flow and failures without exposing sensitive participant records.

## 7. Planned results and discussion

No result is available for this manuscript at present. After a valid protocol and benchmark run, this section will report cohort flow, endpoint and assay eligibility, split counts, exclusions, primary paired estimates, uncertainty, secondary comparisons, calibration, resource use, and robustness analyses. Empty values in draft figures or tables will remain marked as pending until generated from a verified run.

Interpretation will consider sample size and class balance, retrospective cohort composition, assay and site effects, pathway coverage and annotation incompleteness, uncertainty across seeds, and the scope of any external validity claims. A favorable result will not by itself establish clinical utility. A null or unfavorable result will be discussed in light of precision, data eligibility, search variability, and control adequacy. Deviations from the protocol and any change to the endpoint or evaluation design will be dated and explained.

## 8. Planned tables and figures

1. **Figure 1.** Cohort audit and participant flow, from GDC source inventory through eligibility, exclusions, and partitions.
2. **Figure 2.** Experimental tracks and split-local fitting diagram, including pathway and degree-matched randomized graph construction.
3. **Figure 3.** Endpoint-appropriate performance plots. ROC curves and confusion matrices will be included when supported by the selected task. Development and final test outputs will be clearly identified.
4. **Figure 4.** Paired primary D versus C performance differences with participant-level uncertainty across prespecified folds or seeds.
5. **Table 1.** Endpoint contract, assay, cohort inclusion criteria, label source, feature availability, access classification, and analysis unit.
6. **Table 2.** Participant and specimen counts, outcome distribution, missingness, exclusions, and split composition.
7. **Table 3.** Prespecified metrics and uncertainty by model track, with the primary contrast emphasized and exploratory preview metrics identified separately.
8. **Table 4.** Compute budgets, run failures, calibration results, and interpretation stability summaries.

Figures and tables will be generated from versioned run artifacts. Export formats and resolution will be selected for the target journal after its author guidance is reviewed. Until data are verified, placeholders will not contain fabricated values.

## 9. Data, code, and ethics statements

**Data availability.** The analysis will use TCGA-BRCA records accessed through the NCI Genomic Data Commons subject to the access classification and terms of each file. The final article will describe the permitted source, query or file manifest, access date, and any restrictions. Controlled records, if required and authorized, will not be redistributed.

**Code availability.** The pipeline and non-sensitive fixtures are intended for release in the BASIL repository with a versioned environment, protocol, and reproduction instructions. The manuscript will cite the release commit and archive if an archive is created. No release will include credentials, raw participant data, or restricted intermediate artifacts.

**Ethics and oversight.** The project will document the institutional determination and any required review, the GDC data-use basis, and limits on secondary analysis before accessing relevant data. The paper will describe the retrospective nature and cohort limitations of the study. The software is a research tool and its outputs will not be presented as individual clinical recommendations.

## 10. References

The companion [reference library](PAPER_1_REFERENCES.bib) contains starter BibTeX records for the cited method and data-access sources. Bibliographic metadata and the relevant TCGA BRCA cohort publication will be checked against authoritative records before submission.
