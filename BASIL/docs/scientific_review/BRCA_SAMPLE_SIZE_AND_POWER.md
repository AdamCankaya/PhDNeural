# What can 401 participants resolve?

[Evidence and reproduction](README.md) · [Risk R4](SCIENTIFIC_RISK_REGISTER.md) · [Calculator](calculations.py)

## Count feasibility

Agent 01 reports 1,098 screened, 1,073 after the common screen, and 401 eligible (37.4% of the common screen). The separate 410 label count precedes the assay screen. Do not subtract these overlapping pathways as successive exclusions. I checked arithmetic against the aggregate worksheet. Membership, independence and file quality require protected replay.

All pairs below are pN0 / pN1–3. Baseline class proportions are 47.9% / 52.1%. Floor each retained class independently, then reserve the ceiling of one fifth of each. Reduced retention is hypothetical and assumes proportional losses. Actual losses could concentrate in one class or site.

| Retained | Eligible | Reserved | Development | Largest K | Development recall half-widths | Reserved half-widths |
|---|---|---|---|---|---|---|
| 100% | 192 / 209 | 39 / 42 | 153 / 167 | 5 | .0783 / .0750 | .1497 / .1447 |
| 90% | 172 / 188 | 35 / 38 | 137 / 150 | 5 | .0826 / .0790 | .1572 / .1515 |
| 75% | 144 / 156 | 29 / 32 | 115 / 124 | 5 | .0899 / .0867 | .1710 / .1637 |
| 60% | 115 / 125 | 23 / 25 | 92 / 100 | Stop | .1001 / .0962 | .1892 / .1825 |

The 320 development counts permit three folds of 31/33 and two of 30/34. Complements contain 122/134 or 123/133. The 81-person holdout is internal. These are counts only. Assuming one independent group per person, 125 eligible per class allows 20 per validation fold at K=5. With a smaller class of 117–124 use four folds under the proposed rule. Below 117 the pooled floor fails even with fewer folds. Site grouping would require a different feasibility check.

## Precision

For independent Bernoulli outcomes and fixed decisions, the nominal 95% Wilson half-width is largest at proportion .5 in the continuous approximation, h = 1.96 / (2√(n + 1.96²)). Solving h ≤ .10 gives n ≥ 92.1984, rounded up to 93 per class in pooled development only. The 20-per-fold minimum checks support and does not meet this precision target. This is a planning tolerance for specificity and sensitivity. Single-fold half-widths reach .168 and .162. One extra correct test classification moves the respective rate by 2.56 or 2.38 percentage points. Even perfect separation would not validate calibration. Shared training data, site clustering and model selection undermine an independent-binomial interpretation for pooled development decisions.

## Methodological example only

No empirical power estimate exists. To illustrate why covariance matters, imagine independent participants scored by two fixed rules. Each positive's placement is its fraction of negatives outranked, giving ties half credit. Each negative's placement uses the fraction of positives outranking it. In a DeLong-style large-sample approximation the paired AUROC variance is the sum of the two class-specific variances of placement differences divided by their respective class counts.

Assume identical placement SD s = .25 for each class and rule and paired placement correlation r in each class. This is neither raw score correlation nor seed correlation. Use SE = √[2s²(1−r)(1/n₀ + 1/n₁)]. Under constant SE, two-sided α=.05, power for δ=.05 is Φ(−1.96−δ/SE) + Φ(δ/SE−1.96). Approximate 80% minimum detectable difference (MDE) is (1.960 + .842)SE. The script uses unrounded normal quantiles. Each cell shows MDE / power.

| Hypothetical independent sample at these counts | r=0 | r=.5 | r=.8 |
|---|---|---|---|
| 153 / 167 | .1108 / .244 | .0784 / .431 | .0496 / .807 |
| 39 / 42 | .2203 / .097 | .1558 / .147 | .0985 / .296 |
| 115 / 124 | .1282 / .194 | .0907 / .339 | .0573 / .685 |

Independent numerical root solving reproduced the MDEs to four decimals. These are assumed moments, with no evidence that a particular joint distribution holds. The examples omit refitting, ties beyond the placement convention, clustering and multiplicity. The development row illustrates sample-size sensitivity only. Applying fixed-rule inference to overlapping out-of-fold predictions would be unjustified.

## Dependence and estimand limits

The table is a sensitivity calculation for a *fixed pair of scoring rules on independent observations*. Its assumed class-specific placement SD and correlation are not measured quantities. Neither the 81-person reserved set nor the development folds identify power for a model-development procedure that searches, tunes or compares repeated seeds. The preregistered primary quantity is pooled out-of-fold AUROC difference per initialization seed. Those predictions share fitted fold models and training observations across fold fits. Repeated seeds reuse participants and folds, so seed count is not an independent sample size. A participant bootstrap applied to one pooled OOF prediction vector omits refitting and cannot capture model-selection uncertainty. Treat the table strictly as methodological illustration.

As a hypothetical illustration, if within-site correlation were .05 and the mean contributing site size 20, the equal-size design effect would be 1.95. Development class counts 153 and 167 would have approximate effective counts 78.5 and 85.6. These are not power inputs for the model comparison, and actual site sizes and ICC are unknown. Do not infer a site effect or effective sample from this scenario. Unequal sites and few contributing sites need cluster-level methods and can make asymptotic intervals unreliable.

For Paper 1 choose a scientific margin before tuning, specify plausible paired variability including graph and training randomness, and simulate the entire planned comparison under null and alternative scenarios with coverage checks. The simulation must reproduce participant allocation, fold grouping, fold-scoped transformations, hyperparameter selection and repeated seeds. Estimate interval calibration, type-I error under the null, power and MDE under alternatives. Predefine aggregation across seeds and account for shared participants. Report each seed descriptively and do not treat seeds as independent replications. Use participant resampling only with a clear statement of what it conditions on. If precision is inadequate, label the estimate exploratory. Failure to detect improvement cannot establish equivalence.

### Independent verification and executable helper

The [tests](test_calculations.py) independently invert the two-sided normal power equation by bisection using the complementary error function for all nine examples. The closed-form MDE ignores a tiny opposite tail, so it is approximate. The tests also check Wilson thresholds, singular variance rejection, monotonicity under the assumed covariance model and the design-effect example. A paired procedure simulation with refitting is still required before power claims. No simulated value here is an observed patient result.
