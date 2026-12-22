# Supervisor decision sheet and defense preparation

[Recommendation](A2_INDEPENDENT_RECOMMENDATION.md) · [Evidence key](README.md) · [Accountability and closure](SCIENTIFIC_RISK_REGISTER.md)

## Decisions requested

All decisions remain pending. Record decision maker, date, revision, rationale and any restrictions for each. A supervisor decision cannot substitute for pathology, institutional or data-use determinations.

| Decision | Proposed answer | If declined or unresolved |
|---|---|---|
| Does archival assay readout satisfy the Spring baseline objective? | Accept a retrospective ranking exercise explicitly limited to the selected archive. Document the interpretation against #492. | If baseline means before staging, halt. Receipt cannot repair missing chronology. |
| Which disease boundary and population are acceptable? | Subject to pathology review, retain seventh-edition N0 variants in pN0 and N1mi in pN1–3, prior treatment recorded No and flagged missing dates and storage. | Obtain adjudication, repeat selection and power planning for any amended question. |
| Does the precision support April's claims? | Accept only exploratory comparison with 93 development participants per class minimum, 20 per validation class, one sealed 20% per-class ceiling reserve and no holdout inspection. | Choose an explicit precision target and review feasibility before freezing. No post-result resizing. |
| Which estimand and diagnostics should be locked? | Per-seed pooled paired AUROC, prespecified within-fold diagnostic, .50 descriptive threshold, fixed-prediction uncertainty and [sensitivity rules](BRCA_SENSITIVITY_ANALYSIS.md). | Agree revised analysis with statistician before fitting. Do not select a result retrospectively. |
| What constitutes a Paper 1 contribution? | Genuine pathway membership versus degree-matched rewiring at equal search budgets. Set the smallest meaningful AUROC difference, graph and seed repetitions and acceptable uncertainty before search. | Limit claims to feasibility until design and precision are justified. |
| What happens if April controls remain open? | Report blocked criteria and software-only evidence separately. | Escalate schedule or scope changes through the investigator. Keep the test sealed. |

## Questions for the defense

**Why nodal status over stage?** It isolates one pathologic component with two supported groups. Overall stage mixes three components and the metastatic class lacks support. The choice preceded model fitting. It does not make pN biologically easier to infer.

**Why TCGA-BRCA?** A documented participant-to-assay chain, common gene axis and published feasibility audit make the design inspectable. The selected archive is an internal benchmark. Selection and missing timing preclude broad claims about newly diagnosed populations.

**Why these models?** Elastic net regularizes a high-dimensional linear score. A fixed MLP tests a nonlinear alternative on the same folds. Results compare these training recipes. They cannot attribute an advantage to architecture search.

**Why this sample size?** It is the reported eligible intersection. Under the proposed allocation the development classes meet a nominal recall precision criterion. The test classes have approximately ±15 percentage-point worst-case precision. A meaningful paired effect and covariance remain unresolved.

**What is original?** The candidate contribution is testing whether *which genes connect to which pathways* matters beyond equally sparse wiring. Compare real pathways D with rewired C, preserving both gene and pathway degrees, coverage, layer dimensions and trainable parameter counts. Audit edge changes and duplicate graphs. Match folds, tuning opportunities, failures, budgets and stopping. Repeat across graph draws and initializations. Do not treat rewires as new people. Novelty still requires Agent 06's literature assessment. The dissertation's adaptive E versus D question comes later.

**What would the score mean clinically?** It ranks recorded historical categories including low-volume disease. It supplies no evidence for surgery decisions, prognosis, treatment benefit or calibrated risk at diagnosis.

**How is leakage prevented?** Verify source and participant identity, seal the test, exclude endpoint components and metadata, fit transforms only on training participants and validate paired coverage. Require independent replay and adversarial checks. These controls remain unproven for protected execution.

**What could invalidate a positive finding?** Patient overlap, hidden post-treatment signals inconsistent with the claim, failed folds removed selectively, unequal graph budgets or test reuse invalidate the affected claim. A sign reversal under within-fold ranking defeats a stable winner interpretation. Confounding by center can invalidate transport or biological attribution.

**What supports generalization?** No independent external evidence for this exact pipeline. An internal random holdout shares recruitment and laboratory conditions. An independently sampled, comparably staged cohort with locked evaluation is needed to assess transport.

**What remains unknowable here?** Exact chronology for most specimens, completeness of nodal workup, effects in excluded people, achievable performance, training instability and useful effect size. No aggregate calculation supplies those answers. Distinguish an inconclusive estimate from evidence of equivalence.
