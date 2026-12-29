# Statistical analysis plan · TCGA-BRCA baseline comparison

**Draft 1.1.0 · 29 December 2026 · Review before partitioning**

Amends draft 1.0.0 (21 December) for [R12/R13](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8177084077) and [R19/R20](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8177059236). The proposed endpoint remains v1.0.0. [Synthetic verification and decision record](A2_VERIFICATION.md). No analysis, reservation or release is authorized.
[Scientific review](A2_SCIENTIFIC_REVIEW.md) · [Endpoint v1.0.0](endpoint.schema.json) · [Precision worksheet](precision_worksheet.json) · [Evidence](feasibility.md)

## Objective and population

Estimate internal discrimination for the recorded AJCC 7 pathological N contrast using archived primary tumor RNA. Compare fixed elastic net and fixed multilayer perceptron (MLP) procedures on identical development participants. The target population is limited to cases satisfying the reviewed single-edition, specimen, treatment, timing and assay criteria in this release. No extrapolation to other institutions, prospective treatment decisions or future outcomes is planned.

**Primary estimand.** For each prespecified initialization seed, report pooled out-of-fold AUROC for each model and the paired difference, MLP minus elastic net. Higher AUROC is preferable. AUROC is the fraction of positive–negative pairs ranked correctly with half credit for ties. Pooling compares predictions from different fitted folds. A common probability scale matters. Show fold values separately as a diagnostic. The April study is exploratory. No model superiority test, definitive ranking, architecture search or selection on the independent test set is planned.

## Reconciliation and precision

The private acquisition replay counted one case per person and rederived 192 pN0 and 209 pN1–3 labels. Independent arithmetic from the [aggregate flow](../../docs/data/brca_inventory.md) gives 1,098 − 25 − 672 = 401 = 192 + 209. Class order throughout is pN0 then pN1–3. The following are planning counts only. No research assignment exists.

| Set | pN0 | pN1–3 | Total | Approximate worst-case marginal 95% recall half-width by class |
|---|---:|---:|---:|---|
| Eligible | 192 | 209 | 401 | No performance analysis on the full cohort |
| Sealed test | 39 | 42 | 81 | 0.1497, 0.1447 |
| Development | 153 | 167 | 320 | 0.0783, 0.0750 |
| Validation per fold | 30–31 | 33–34 | 64 with balanced remainders | 0.166–0.168, 0.159–0.162 |
| Training per fold | 122–123 | 133–134 | 256 with balanced remainders | No validation claim |

Reserve the ceiling of one fifth of each eligible class once after freeze and authorization. Subtract these 39 and 42 people from each respective class. Five folds can distribute the development counts as three folds of 31/33 and two of 30/34. A case UUID must correspond one-to-one with a participant. Never split specimens or repeated observations across groups. B must verify disjoint membership, exact row and feature identities, repeatability after input reordering and test inaccessibility. Keep test identities and outcomes sealed from development, reports and demonstrations.

For class recall, use the maximum [Wilson score](https://doi.org/10.1080/01621459.1927.10502953) half-width at proportion 0.5, h(n) = 1.96 / (2√(n + 1.96²)). Full development widths are about 0.157 and 0.150. The proposed tolerance h ≤ 0.10 requires n ≥ 93 because h(92) = 0.1001 and h(93) = 0.0996. This is an independent-person planning approximation for specificity and sensitivity. Shared training sets and site clustering can increase dependence. The choice of tolerance and a separate 20-per-class fold floor are investigator decisions.

Before fitting, try K = 5, 4, 3, 2 in order and take the largest feasible K. Require ≥93 in each development class, ≥20 of each class in every validation fold and both classes in every training complement. Stop if no K works. With unrestricted single-person groups the smaller eligible class needs 125 for five folds or 117–124 for four. Fewer than 117 fails pooled precision regardless of K. Never reduce K because of observed performance.

**Power remains unknown.** The counts do not determine the AUROC, the correlation of the paired scores or the sampling variance of their difference. No effect size or detectable improvement is assumed. A future confirmatory comparison requires a justified relevant difference and a design accounting for paired predictions, clustering and refitting.

## Locked inputs proposed for review

1. B must reproduce the [verified retrospective selection](SOURCE_BINDING.md). Exclude missing or conflicting reference labels under the original first-failure rules. Missing assay, nonfinite or negative TPM, inconsistent axes, undocumented parents and unverified permission stop the run. No outcome imputation, alternate specimens after failure or placeholder times.
2. Use only the 60,660 ordered versioned-gene TPM values. Fit every learned filter, imputer if separately approved, variance rule, scaler or feature selector within the training fold. Retain the exact feature order and fitted training membership. No use of validation or test features to learn preprocessing.
3. Before authorized evaluation, record model settings, regularization, training limits, initialization seeds, fold assignment policy and seed, environment, numerical tolerances and failure handling. Both models receive the same training and validation people. No outer-fold threshold selection, calibration fitting or early stopping. Any added tuning requires a reviewed inner training partition.
4. C must provide exactly one finite probability pair per participant, model and seed. Verify class order, values in [0,1], sums within the frozen tolerance, identical labels and held-out coverage before scoring. No repeated seed counts as another participant.

## Measures, uncertainty and failures

Column 1 (zero-based) is pN1–3. At probability ≥0.50 predict pN1–3. The threshold is a prespecified descriptive operating point without a clinical utility claim. In addition to AUROC show ROC and precision–recall curves, average precision with the sample prevalence reference, sensitivity, specificity, positive predictive value, balanced accuracy and mean squared probability error (Brier score). Higher is preferable except for Brier score. Report confusion counts and row fractions with true classes as rows. Describe calibration using ten fixed equal-width bins on [0,1], placing 1 in the last bin. Display denominators, mean predicted probability and observed fraction only where disclosure review permits. Calibration is descriptive.

For each seed, perform 2,000 nonparametric [bootstrap](https://doi.org/10.1214/aos/1176344552) draws with replacement at participant level using seed 492. Each draw samples the full development size and applies identical indices to both predictions and the observed label. Recompute each scalar measure and the within-draw MLP minus elastic net contrast. Use linear empirical 2.5th and 97.5th percentiles. [Robin et al.](https://doi.org/10.1186/1471-2105-12-77) discuss paired ROC inference. The draw count, seed and validity floor are local proposals.

A zero denominator makes the affected metric undefined. Mark it unavailable and give the reason. A paired contrast needs two defined values on the same draw. Count valid and invalid draws per measure and contrast and withhold intervals below 1,900 valid draws. Never replace undefined values with zero. Conditional intervals hold observed predictions fixed. They omit training, tuning, site sampling and split uncertainty. Show fold and initialization variation separately without pooling repeated rows, averaging interval endpoints or choosing the best seed.

A missing, failed, duplicated, mismatched or nonfinite fold invalidates the planned comparison. Record a private failure and withhold the combined analysis. Reject missing seeds and unmatched patients. Investigate, preserve the failed attempt and rerun only under a documented approved revision with the sealed test untouched. Never silently drop a fold, replace a model or backfill a score.

## Sensitivity and change control

### Fold comparability · proposal awaiting statistical review

The primary proposal remains pooled out-of-fold AUROC per seed. Pooled ranks compare some participants scored by different fits. A shift common to every score within one fold can alter those comparisons while preserving every ranking within that fold. See [Parker et al. on pooling bias](https://pubmed.ncbi.nlm.nih.gov/17764577/) and [C’s synthetic illustration](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7928617938). Neither establishes the magnitude or direction of any bias here.

For fold k let Pₖ and Nₖ be its positive and negative counts. The proposed balanced allocation gives 3 × 31 × 33 + 2 × 30 × 34 = 5,109 same-fold pairs among 153 × 167 = 25,551 pairs. About 80% of pooled pairs would span fits. These are dependent comparisons from planned counts, not independent observations or actual assignments. Recalculate from the approved fold counts if allocation changes.

Before fitting, decide whether to add a descriptive sensitivity analysis. For each model and seed, divide the sum of Pₖ × Nₖ × AUROCₖ by the sum of Pₖ × Nₖ across all planned folds. This weights each within-fold positive–negative pair equally. Use identical folds and half credit for ties. Report the paired MLP minus elastic net contrast alongside the pooled contrast and flag any change of sign or tie. Never select an estimand by its result. Retain all support and failure rules. No sealed test data, superiority inference or interval for this diagnostic is proposed. Fixed-score intervals cannot measure refitting or split uncertainty.

Each fold still uses its own fitted model. The diagnostic summarizes rankings within those fits. It cannot establish unbiased performance for one model fitted on all development data or resolve variation from refitting or repartitioning.

### R19 · Proposed reporting and abstention rule

Recommendation for the pending decision above: prespecify both summaries. Keep P primary and W descriptive. For each fixed seed, let P be pooled MLP AUROC minus pooled elastic net AUROC, and W the difference between the corresponding within-fold pair-weighted AUROCs. Use the same participants and folds for both models. Report both model values, P, W, P − W, total positive × negative pairs, each fold's pair count and their sum. P includes cross-fit pairs. With equally divided classes, 1/K of pooled pairs come from the same fold, so 80% compare different fits at K = 5. This fraction does not estimate bias.

For each summary compare the two integers 2 × wins + tied pairs on common support before division or rounding. With missing required support withhold the comparison. Distinguish these cases:

| P and W | Interpretation |
|---|---|
| Both zero | Neither contrast separates the models. No evidence of equivalence or chance performance follows. |
| Only P zero | Primary tie. W cannot break it. |
| Only W zero | Pooled direction lacks within-fit support. Withhold preference. |
| Opposite signs | Direction depends on the comparison. Report inconclusive. |
| Same nonzero sign | Describe direction and magnitude gap only. |

Always show every fixed seed. Do not vote, switch estimands, select settings or declare an overall winner from these results. Suppress any directional preference across conflicting seeds. No confirmatory family, multiplicity correction or superiority claim is proposed. A confirmatory aim requires a separate reviewed plan before outcomes.

### R20 · Joint bootstrap accounting

For each seed, metric and model record the defined draw set and counts, undefined reasons and interval status. For the paired difference intersect those two sets by draw index, subtract on each common draw and then compute percentiles. Record both marginal counts, joint valid and undefined totals, reason counts with overlaps identified, bounds or an explicit suppression reason. Never refill or zero-impute a draw. An incomplete required prediction invalidates the planned comparison before resampling.

Synthetic check on draws 1–2,000: if elastic net is undefined on 1–51 and MLP on 51–101, both have 1,949 defined draws, but only 1,899 coincide. Suppress the contrast interval. Moving MLP failures to 50–100 yields 1,900 common draws, passing only the proposed count gate. Neither case establishes coverage, precision or power. No interval is proposed for W or P − W.

### Other planned checks

- **Attrition.** Floor each retained class size before reservation. At 90%, 75% and 60% retention, development counts are 137/150, 115/124 and 92/100. The last scenario fails precision. Differential exclusions require actual class-specific recalculation.
- **Preservation and timing.** OCT alone gives 89/117 before reservation and fails. Recorded procurement alone is also insufficient. Do not fit these as comparable primary studies. Describe missingness and review uncertainty. An amended eligibility criterion requires a new protocol version and a fresh audit.
- **Sites and workflow.** Inspect development distributions by submitting site, preservation and STAR revision. Review aggregate errors by supported strata under the disclosure policy. A leave-large-site-out comparison needs prior approval, adequate support, separate training within each resample and the same untouched test. Withhold unsupported subgroup metrics. Avoid selecting an analysis by its outcome.
- **Recalculation.** After any approved change to release, mapping, timing, linkage, preservation or quality rules, rerun the disjoint flow, dual class totals, ceiling reservation, K checks, widths and bias assessment before a new freeze. Never recycle a stale manifest, use previously exposed test information or revise criteria on observed scores.

**Pending decisions.** The investigator and statistical reviewer must accept the estimand, precision tolerance, fold floor, threshold, seed reporting, conditional uncertainty, sensitivity analyses and disclosure rules. B, C and Integration must demonstrate preprocessing, paired coverage, independent reproduction and authorization for the exact approved run. This draft makes no assignments and authorizes no model fitting.
