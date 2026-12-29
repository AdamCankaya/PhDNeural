# Examiner objection register — provisional A2, B1 and B2

Athena 06 · SCHOLARSHIP · 28 December 2026
Prepared from the existing literature matrix, overlap review, reporting guidance and source notes. This register anticipates examination questions. It does not settle the endpoint, freeze a cohort, approve analysis or report BASIL results. April preview scope is a retrospective, fixed-baseline comparison only if the investigator and qualified reviewers confirm the target, eligibility and timing. Later graph-informed search, multi-omic, prospective and clinical-utility studies are future work.

## Endpoint and interpretation

### E01 — “What exactly is the endpoint, and why call it axillary nodal status?”

**Answer.** The available proposal concerns a recorded pathological regional nodal category. Regional pN includes categories that are not axillary-only. The seventh-edition breast table distinguishes pNX, pN0 qualifiers and micrometastatic disease, and includes internal-mammary and supraclavicular categories. “Axillary” is appropriate only for a separately adjudicated axillary target.

**Evidence or design needed.** Retain the original source label, edition, clinical/pathological and treatment context, node basin, isolated cells, micrometastases and unknowns. Obtain a qualified pathology crosswalk before any binary grouping. Preserve counts by original category and exclusions.

**Scope limit.** The public staging table [AJCC7] establishes terminology. It does not validate the proposed mapping or show that every TCGA record is comparable.

### E02 — “Could the RNA have been measured after the pathology result?”

**Answer.** Yes. Retrospective tumor expression can be associated with an already observed label. That is not a forecast of future nodal spread. The current public metadata do not establish when tissue was excised, when an assay became available or when pathology was known.

**Evidence or design needed.** Define the index time and intended use. Build a dated chain from diagnosis, surgery, collection, processing, assay and pathology. Preserve missing and conflicting dates as unknown. For a future-prediction claim, specify a forward horizon and establish that every predictor was available before it.

**Scope limit.** [LEAK] explains why timing matters. [GDC-SAMPLE] defines a sample processing-receipt interval. [GDC-DX] permits multiple editions. Neither by itself establishes assay or pathology availability.

### E03 — “Is this prediction, prognosis, diagnosis, or retrospective classification?”

**Answer.** On current evidence it can only be described conditionally as retrospective classification or association with a recorded pathological category, at a specified assay readout if that timing is verified. It is not a prospective prediction, causal explanation, clinical test or treatment recommendation.

**Evidence or design needed.** Align the question, endpoint, predictors and index time in a prespecified protocol. State what information was available at the claimed prediction time. If temporal order cannot be established, keep that limitation explicit and remove prospective wording.

**Scope limit.** Terminology guidance does not create temporal evidence. [TRIPOD] supports transparent reporting, not endpoint validity.

### E04 — “Why use TCGA-BRCA if it is an archived convenience cohort?”

**Answer.** Archival availability permits a bounded feasibility study, but specimen submission, survival, treatment, tissue quality and availability of complete fields can select the analyzed cohort. Results may not transport to a consecutive clinical population.

**Evidence or design needed.** Report the data-release pin, inclusion flow, missingness by endpoint and covariates, treatment and specimen exclusions, duplicate resolution and the target population. Compare included and excluded records using authorized aggregate information. Add a separate external cohort only after endpoint and assay harmonization.

**Scope limit.** [SELECTION] compares archive and population cases. [TCGA] describes the resource and molecular characterization, not an unbiased sample for this specific question. Selection analyses do not recover an unobserved target population automatically.

## Cohort construction and data handling

### E05 — “What is the independent unit, and how do you prevent patient leakage?”

**Answer.** The patient is the independent unit for partitioning. Multiple samples, aliquots, lesions or repeated records from one person must not cross train and evaluation partitions.

**Evidence or design needed.** Deduplicate by a verified patient identifier, define a deterministic patient-level split before preprocessing or model selection, and audit overlap among every partition and paired model input. Keep an immutable split manifest and report the number of patients and samples separately.

**Scope limit.** [SPLIT] illustrates identity leakage in digital health. The project protocol governs grouping here. Synthetic checks can verify software behavior. They do not prove that a real cohort manifest is valid.

### E06 — “Could normalization, feature selection or imputation leak information?”

**Answer.** Yes, if any data-dependent transform is fit before splitting or on held-out observations. Batch correction and feature selection are especially vulnerable when they use cohort-wide outcomes or distributions.

**Evidence or design needed.** Fit imputers, scaling, filtering, feature selection, batch adjustment and tuning inside each training fold. Apply stored training transforms to its held-out fold. Audit object lineage and prove held-out rows cannot alter fitted state. No preview transform may learn from the test distribution. Missing assay values cannot be filled under the proposed contract.

**Scope limit.** [HORNUNG] and [AMBROISE] support selection-aware validation concerns. [STAR] documents expression products, not an approved BASIL preprocessing recipe or a guarantee against leakage.

### E07 — “Are multi-omic features actually available and comparable for the same patients?”

**Answer.** That is not established by a project-level label such as TCGA-BRCA. Assay type, aliquot, tissue, platform, release and missingness can differ across modalities and patients.

**Evidence or design needed.** For each proposed modality, verify authorized file-level coverage, participant and aliquot linkage, release, assay pipeline and timing. Report modality-specific denominators and missingness. Define common-patient and modality-specific cohorts before splitting. Include a unimodal baseline on an identical evaluation set.

**Scope limit.** [OMICS] supplies methodological guidance. [TCGA] and [STAR] support resource and pipeline context. They do not establish paired multi-omic coverage or permit access. Multi-omic fusion remains future scope unless independently authorized and specified.

### E08 — “Could missingness or technical batch encode the label?”

**Answer.** Yes. Tissue quality, institution, processing era, assay availability and label completeness can be associated with both observability and outcome. A missing date is not evidence of a particular sampling time.

**Evidence or design needed.** Describe missingness and technical variables by label and split. Keep availability indicators out of preview predictors. Compare prespecified sensitivity analyses, including site or batch grouping where supported. Escalate unsupported strata instead of interpreting unstable estimates.

**Scope limit.** [GDC-DX], [GDC-SAMPLE] and [STAR] provide field and pipeline definitions, not proof of a causal batch effect or a clean observation process.

## Model comparison and validation

### E09 — “Why compare an elastic-net model with an MLP?”

**Answer.** The comparison can ask whether a fixed nonlinear baseline ranks the agreed labels differently from a regularized linear model under the same patient partitions and information. It cannot establish that an MLP is generally superior.

**Evidence or design needed.** Prespecify model inputs, target encoding, score direction, tuning budget, seeds, failures, metric and paired comparison. Apply the same eligible patients and fold-specific information to both. Retain every paired comparison and its uncertainty under the applicable disclosure rules.

**Scope limit.** The [analysis plan](https://github.com/AdamCankaya/PhDNeural/blob/717af58fa2c43d03a6e8129c94346f6261687b8e/BASIL/experiments/brca/STATISTICAL_ANALYSIS_PLAN.md) fixes the two procedures. [DALTON], [LI] and [DIHGE] use different cohorts or predictor sets and do not validate this exact comparison.

### E10 — “Do you tune and select features on the evaluation data?”

**Answer.** They must not influence model selection. Repeatedly choosing features, hyperparameters, thresholds or a headline model from the same held-out scores produces optimistic estimates.

**Evidence or design needed.** Use nested or otherwise explicitly separated training-only selection. Fit preprocessing and feature selection within the inner training process. Keep the outer evaluation untouched until decisions are locked. Record all attempted configurations and distinguish exploratory from confirmatory summaries.

**Scope limit.** [AMBROISE] explains selection bias in expression analyses. [TRIPOD] and [PROBAST] help expose reporting and bias risks. Neither certifies an individual implementation.

### E11 — “Why report pooled out-of-fold AUROC?”

**Answer.** The project proposal keeps pooled out-of-fold AUROC difference (P, MLP minus elastic net) primary for each fixed seed. A weighted within-fold contrast (W) compares pairs scored by the same fit within each model. Cross-fold score shifts can change P without changing W. The literature motivates this concern but does not estimate its size here.

**Evidence or design needed.** Before fitting, specify P and W, report P, W, P − W and each pair denominator, and keep both summaries for every seed. Classify signs before rounding using differences in twice the wins plus tied pairs on common support. Tied score pairs receive half credit. Show concordant signs with a magnitude gap as descriptive agreement only. A primary tie with nonzero W stays a tie. If P is nonzero but W is zero, there is no same-fit support for a directional preference. Opposite signs are inconclusive and do not support a preferred model. Two zero contrasts show no difference on either summary. Neither equivalence nor chance performance follows. Missing pair support is undefined. Conflicting seed directions rule out an overall preference. Do not switch summaries, vote over seeds or select on outer scores. These are provisional project rules from [Sage’s clarification](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8177059236).

**Scope limit.** Sage’s examples are fabricated checks of interpretation. They are not literature results, empirical BASIL outcomes or statistical approval. [PARKER] motivates caution about pooled cross-fit rankings but does not establish these proposed rules or a bias correction. [The review excluded Athena-authored sources and conclusions from independent verification](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8174179276).

### E12 — “Does the reported confidence interval account for model redevelopment?”

**Answer.** No. The proposed participant bootstrap resamples fixed out-of-fold scores. It omits refitting, preprocessing and selection uncertainty. Repeated seeds reuse participants and folds, so they are not independent samples.

**Evidence or design needed.** For each metric, paired contrast and seed, report each model’s valid and undefined counts, the joint valid and undefined counts, reasons for exclusions and whether bounds are withheld. In Sage’s fabricated example, each margin has 1,949 valid draws but their contrast has 1,899 and its proposed interval is suppressed. With two overlapping invalid draws instead of one, each margin remains at 1,949 while 1,900 are jointly valid, which passes the proposed count gate only. Do not refill invalid draws or replace undefined values with zero. A missing required prediction invalidates the comparison before resampling. Passing the count gate establishes neither interval coverage, adequate precision nor power. These counts and rules are provisional project checks in [Sage’s clarification](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8177059236).

**Scope limit.** [LEDELL] studies a specific cross-validated AUC estimator and asymptotic inference. [VAROQUAUX] discusses small-sample instability. Neither validates coverage for this paired pooled fixed-score contrast. [Sage’s calculations are fabricated checks](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8177059236), not study results or a power analysis. [Independent review excluded Athena-authored source conclusions](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8174179276).

**Examiner follow-up.** Does the current implementation enforce the whole proposal? [Sage’s later synthetic tests](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8177618512) demonstrated the paired interval boundary for positive predictive value. Those tests used different marginal counts from the fabricated masks above. The ranking flag still collapses double ties, either single tie and sign reversals. Correct suppression in a fixture cannot establish coverage or remedy the reporting ambiguity.

### E13 — “Where is the independent external validation?”

**Answer.** It is not supplied by a random split of one archive. An external study is useful only if endpoint definitions, treatment context, specimen timing, assay pipeline and feature availability are sufficiently comparable.

**Evidence or design needed.** Verify the cohort’s patient-level independence, site and release, target mapping, eligibility and assay pipeline before transport claims. Predefine a no-retuning external assessment or label any adaptation as a new analysis.

**Scope limit.** [DALTON] reports cross-cohort expression-classifier experiments in its abstract. [LI] reports a mixed clinicopathological axillary nomogram and GEO check in its abstract. [DIHGE] and [SHRIVER] have different endpoints or designs. These sources challenge broad claims but do not establish a harmonized external validation for BASIL.

### E14 — “Can this sample support the number of parameters and claims proposed?”

**Answer.** A proposed per-class ceiling reserve leaves n − ceil(n/5) development participants from an eligible class of size n. With unrestricted single-person groups, the smaller class needs 117 for the proposed four-fold fallback and 125 for five folds. These thresholds address the proposed pooled support rule, not paired AUROC precision or development-procedure power.

**Evidence or design needed.** Under the stated planning arithmetic, n=116 leaves 92 and stops, n=117 leaves 93 and allows four folds, n=124 leaves 99 and allows four, and n=125 leaves 100 and allows five, assuming balanced allocation and all other checks. A marginal Wilson recall half-width of 0.10 is crossed between 92 (0.10010) and 93 (0.09959). That does not demonstrate precision for the paired contrast. With equal class counts across K folds, 1/K of pooled positive-negative pairs are within the same fold. At K=5, 80% compare scores from different fits. This is structural arithmetic, not an estimate of bias. These are provisional calculations from [Sage’s clarification](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8177084077), not observed cohort evidence. Obtain investigator and qualified statistical review of the estimand, precision, fallback and abstention rules before outcomes.

**Scope limit.** The literature does not validate these project thresholds or establish power for model development. [Synthetic split checks](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8177684920) reached preprocessing. The model fixture uses a different, smaller roster. A claim of end-to-end validation would require one adequately supported fixture with matched identities, split receipt, feature policy and paired replay. [Sage’s calculations are planning and structural illustrations](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8177084077). [The prior independent review excluded Athena-authored material](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8174179276).

### E15 — “Do archive cohort differences invalidate comparisons with published papers?”

**Answer.** They can make direct numerical comparison misleading. TCGA reuse across studies creates possible overlap, not proven overlap. Different counts cannot determine an intersection. Axillary and regional nodal endpoints are not interchangeable.

**Evidence or design needed.** Compare source cohort, release, specimen period, treatment exclusions, patient identifiers where authorized, label categories, assay and selection process. Keep overlapping TCGA studies as related evidence until independence is demonstrated.

**Scope limit.** [DALTON], [LI], [DIHGE] and [SHRIVER] are contextual sources with different estimands. No pooled denominator or replication count follows from their published sample sizes.

## Reporting, contribution and examination boundaries

### E16 — “Does pathway enrichment or a strong score prove biological mechanism?”

**Answer.** No. Predictive association and post hoc enrichment do not identify mechanism. A sparse network can perform well because of capacity or regularization rather than pathway membership.

**Evidence or design needed.** Separate predictive claims from mechanistic hypotheses. For future Paper 1, define versioned graph priors, mapping, feasible nulls, matched capacity and tuning, replicate graph draws and an independent biological validation plan before making biological claims.

**Scope limit.** [PRPS] motivates purity and flow-cell sensitivity checks in TCGA RNA-seq. It does not establish site causation in this cohort. The graph-prior work is a future proposal and does not expand the April preview.

### E17 — “Is the literature review systematic, and are the sources independently verified?”

**Answer.** The prior review is purposive and structured, not a registered systematic review or meta-analysis. Bibliographic identity and selected passages were checked. Access depth varies. Dalton and Li were abstract-only in the prior review.

**Evidence or design needed.** Preserve queries, dates, exclusions, exact identifiers, source passages, correction status and access level. Obtain full methods through authorized access before relying on details absent from abstracts. Use a second reviewer for sources materially authored by Agent 06.

**Scope limit.** [TRIPOD] covers reporting. [PROBAST] denotes PROBAST+AI for bias and applicability. Neither converts a targeted review into a systematic review or supplies missing clinical evidence.

### E18 — “What result would change the conclusion, and who may approve it?”

**Answer.** This register makes no scientific conclusion. The pooled and within-fold summaries, precision thresholds and abstention rules are project proposals. The investigator and a qualified independent statistician must decide the estimand, inconclusive rule, precision target and multiplicity policy before outcomes. Endpoint, chronology and eligibility also require the appropriate clinical, pathology and supervisory review.

**Evidence or design needed.** Record each decision, alternatives, accountable reviewer, exact revision and recheck condition. Require independent reproduction of the fabricated tie, reversal and joint-validity cases. If endpoint timing or cohort comparability cannot be established, narrow the claim or stop the affected use.

**Scope limit.** Sage’s examples are synthetic and provide no empirical performance, independent cohort validation, statistical adjudication or approval. Athena’s earlier literature and conclusions are expressly excluded from independent verification as disclosed in [the review record](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8174179276). This register is examiner preparation only and confers no research permission, data access, freeze, training or publication authority.

## Source key

All bracketed keys resolve in the [verified evidence matrix](EVIDENCE.md). See the [decision guide](README.md) for contract links and remaining human decisions, and [provisional methods](METHODS.md) for the proposed support, comparison and suppression rules. Abstract-only limits apply throughout.
