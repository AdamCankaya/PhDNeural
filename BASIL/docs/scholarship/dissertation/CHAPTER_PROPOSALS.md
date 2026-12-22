# Dissertation chapter proposals

**Status:** evidence-led proposal, 21 December 2026. This document proposes text and structure for integration after investigator review. Bracketed placeholders require verified evidence. Citation keys refer to the scholarship bibliography and must be checked before publication.

## Abstract framework

This dissertation will investigate whether adaptive selection of biological constraints improves neural architecture search for disease-specific molecular prediction. Pathway-informed connectivity provides a structured inductive bias, while its restricted graph family may omit useful relationships or encode incomplete annotations. The study will compare classical predictors, unconstrained search, degree-matched randomized sparse search, strict pathway-constrained search and an adaptive biological search under prespecified resource and evaluation protocols. The primary claim will depend on paired, uncertainty-aware comparisons across eligible independent disease cohorts. **Results pending:** [eligible cohorts and endpoints], [primary contrasts and estimates with intervals], [compute costs], [interpretation stability]. No empirical conclusion is asserted here.

## Chapter 1: Introduction

### Motivation and problem

Molecular prediction often combines many measured variables with relatively few independent participants. Neural models can represent nonlinear relationships, but their flexibility makes them vulnerable to unstable fitting and optimistic evaluation in small cohorts. Architecture search adds a second selection process: a candidate is chosen using data-dependent validation scores. A biological pathway can constrain connectivity and make a model easier to relate to prior knowledge, yet it also changes parameter count and capacity. Comparing a pathway model only with a dense network cannot identify whether any difference arises from biological membership, sparsity, or the search procedure.

BASIL studies how much pathway structure should be retained within a bounded architecture search. The central scientific question is whether adaptive retention adds predictive value beyond a strict pathway constraint when resource use and evaluation are controlled. Related contrasts test whether pathway membership contributes beyond matched random sparsity and whether adaptation benefits from biological information rather than additional tuning flexibility [@Elsken2019; @Elmarakeby2021; @Hao2018].

### Problem definition and research questions

For disease cohort *d*, let the admissible architecture family be defined by an assay-specific feature mapping, a versioned pathway prior, and an edge or compute budget. The target is an endpoint frozen before model fitting. The primary estimand is the prespecified paired difference in the primary metric between adaptive biological search (E) and strict pathway-constrained search (D), evaluated on the same eligible participants under the approved design. Secondary estimands compare D with degree-matched randomized sparse search (C), and E with an adaptive randomized-prior control. Metric, direction, effect margin, interval procedure and multiplicity handling remain endpoint-card decisions.

1. Under matched resource budgets, does E improve the prespecified primary metric over D?
2. Does D improve over C, supporting a contribution from pathway membership beyond sparsity?
3. Does E improve over an adaptive randomized prior, separating biological information from tuning flexibility?
4. How do these contrasts vary with training size and search budget, and what measured compute and memory do they require?
5. Are predictive conclusions and biological attributions stable across seeds, resampling and annotation perturbations?

These are hypotheses to test. Null, adverse and inconclusive estimates are reportable outcomes. Five disease-specific studies are the plan target, subject to eligibility and access; no fitted model is pooled across diseases. Endpoint choice must not be changed after observing scores.

### Proposed contributions

The intended contributions are a formally specified adaptive biological constraint search method; a controlled benchmark that separates biological membership, sparsity and adaptation; a reproducible disease-specific evaluation protocol; and evidence about when pathway constraints help or fail. Implementation status and scientific evidence must be reported separately. A software implementation, synthetic engineering check, or BRCA baseline comparison alone does not establish the adaptive method's scientific contribution.

## Chapter 2: Background and related work

Neural architecture search selects model structure using a search space, candidate-generation strategy and validation criterion. Search itself can overfit validation data, and resource allocation affects which candidates receive evaluation [@Elsken2019; @Li2018]. A fair comparison therefore requires an explicit budget, nested or otherwise prespecified selection procedure, and disclosure of all tried configurations.

Biologically informed models encode prior relations in connectivity or representations. P-NET demonstrates pathway-structured prediction in cancer [@Elmarakeby2021]. PASNet models gene-to-pathway relationships for prognosis [@Hao2018]. These approaches establish credible competing methods and weaken broad claims that pathway-based neural prediction is itself novel. The narrower question is whether adaptive retention, under matched controls, adds value beyond a fixed biological structure. Multi-omics factor analysis provides a complementary latent-factor approach when multiple modalities are eligible and aligned [@Argelaguet2018]; it does not justify requiring paired modalities in the BRCA preview.

High-dimensional, low-sample-size settings make feature selection and preprocessing part of model fitting. All transformations, feature selection and architecture selection must use training data only. Patient-level grouping must precede fitting. Reusing validation data to tune a procedure biases performance estimates [@Ambroise2002; @Varma2006]. TCGA is a major cancer genomics resource, but cohort availability does not establish that a particular endpoint, assay timing or sample mapping is suitable [@TCGA2012].

## Chapter 3: Research methodology

Each disease adapter will define one population, index time, endpoint, observation window, assay, unit of analysis, access basis and eligible baseline predictors before fitting. Cohort flow will count unique people and document exclusions, repeated specimens, missingness and label support. Endpoint components and future follow-up are excluded as inputs. Feature mapping and annotation versions are frozen and recorded.

Participants are grouped before partitioning. Preprocessing and feature selection are fit within development training folds. Architecture search uses development data only. The final test, if authorized and available, remains sealed until the protocol and candidate are frozen. Where sample size requires nested evaluation, the nesting and estimand are prespecified. Synthetic fixtures support engineering tests only and are technically segregated from research inputs and results.

The five comparison tracks are A, classical models including elastic net and tree ensembles; B, unconstrained dense NAS; C, degree-matched randomized sparse NAS; D, strict pathway-constrained NAS; and E, adaptive biological NAS. Fixed-network ablations distinguish search from architecture choice. E versus an adaptive randomized prior controls tuning flexibility. Compute limits, trial counts, stopping rules, randomization invariants and failure handling are documented before runs.

## Chapter 4. Biological knowledge and sparse controls

For each disease, report the prespecified primary metric and paired participant-level contrast with uncertainty. Report class counts, denominators, threshold rule where applicable, calibration, secondary metrics, search cost, memory and interpretation stability separately. Account for multiplicity across secondary contrasts and diseases. Do not treat seeds or repeated folds as independent participants. Report learning curves only under a prespecified sampling design. [Insert statistical plan and interval method after Agent 5 review.]

Biological plausibility is evaluated as a stability and concordance question, not causal proof. Compare attribution stability across seeds and resamples and test sensitivity to annotation perturbation. Pathway enrichment or overlap is exploratory unless independently specified and corrected for multiplicity. Predictions and attributions do not establish mechanism, clinical utility or patient benefit.

## Chapter 5. Adaptive biological constraints

Let candidate graphs share a budget of admissible edges. At each search step, a proposed retention level restricts the balance of annotated and alternative connections. The choice must use inner training and validation evidence alone. The precise update policy remains a design decision. Log each transition, rejected proposal and resource cost. A policy that only selects among a fixed grid should be evaluated as a hyperparameter procedure. BioNAS already optimizes predictive and biological objectives together [@BioNAS]. The narrower hypothesis concerns the effect of learned retention relative to fixed and randomized controls.

## Chapter 6. Independent disease models

The first proposed question concerns recorded AJCC 7 regional nodal status at diagnosis, characterized retrospectively from archived primary tumor expression. This task cannot establish information availability before staging. Timing and treatment ambiguity require adjudication. The April benchmark considers elastic net and a fixed MLP. Only the later matched comparison can address the membership question. Evidence of weak nodal discrimination [@Dalton2025] makes precision and feature eligibility central to interpretation.

For each eligible disease, record the endpoint, admissible assay, feature coverage, label support, effect estimate and uncertainty separately. [Insert study-specific flow diagrams and exclusions after approval.] Heterogeneous outcomes preclude a single performance ranking without a justified common estimand. Recurrence across independent studies and transfer to unseen diseases are different hypotheses.

## Chapter 7. Interpretability and efficiency

Compare pathway ranks across splits, graph draws and seeds. Assess whether highly ranked terms remain stable after membership randomization [@Caranzano2026]. A stable rank is a candidate for independent investigation. Causal interpretation requires separate evidence. [Insert matched resource curves, failure counts and stability estimates.]

## Chapter 8. Results and discussion placeholders

For each cohort insert the verified flow diagram, endpoint card, model eligibility table, paired primary contrast, uncertainty interval, calibration, resource measurements and robustness results. Do not fill placeholders with smoke or synthetic outputs. Interpret improvements only within the observed cohort and design. If E does not outperform D, state that the adaptive hypothesis was unsupported under the tested conditions. If D does not outperform C, do not attribute a gain to biological membership. Discuss imprecision, access limitations, assay and annotation coverage, search budget, cohort shift and external validity.

## Research integrity and threats to validity

The principal leakage threats are patient overlap, repeated specimens across partitions, future or target-derived fields, preprocessing before splitting, feature selection on held-out labels, repeated adaptive use of validation data, and synthetic fixture contamination. Controls include immutable split records, training-only transforms, endpoint feature allowlists, sealed-test access records, negative tests and lineage checks under the current P0 amendment. Research release remains gated by required independent verification.

Construct validity depends on whether the endpoint measures the stated task and whether the assay is available at the stated prediction time. Internal validity depends on split integrity, matched resources and unbiased selection. Statistical conclusion validity depends on class support, uncertainty, multiplicity and adequate precision. External validity is limited by cohort, site, assay, annotation and disease coverage. Reproducibility requires versioned data lineage, code, environment, configuration and aggregate outputs, subject to access and licensing restrictions. No restricted full text, patient-level records, identifiers or individual predictions belong in public artifacts.

## Chapter 9. Conclusions and future work

[State which comparisons were identifiable, with direction, precision and limits. Identify failed hypotheses.] If adaptive and fixed policies are indistinguishable at adequate precision, the contribution may lie in identifying where simpler constraints suffice. Independent replication, transfer and additional assays require new eligibility and validation decisions.

Consult the [evidence matrix](../evidence_matrix.csv) and [claim review](../literature/APPRAISAL.md) before integration.
