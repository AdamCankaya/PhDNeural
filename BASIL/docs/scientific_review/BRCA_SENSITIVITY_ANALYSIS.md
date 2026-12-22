# Sensitivity decisions before fitting

[Statistical plan assessment](BRCA_STATISTICAL_REVIEW.md) · [Risk register](SCIENTIFIC_RISK_REGISTER.md)

These are proposed checks for review, with no current authority to run a study. Define the allowed outputs and thresholds in advance. Keep all diagnostics in development, preserve the sealed test and never pick a cohort or estimator by its score.

| Order | Question and comparison | Evidence and stop rule |
|---|---|---|
| 1 · R1 | Would exclusions of the N0 isolated-cell and molecular variants together, then N1mi separately, change the question or support? | First request permitted aggregate retention by class and reasons. Keep the primary labels unchanged. For a newly defined cohort require an amendment and recalculated feasibility. For a restriction of existing development predictions require the same locked membership, both models, ≥93 per class pooled and ≥20 per class in every validation fold for a comparable analysis. Otherwise counts only. |
| 2 · R2 | Is timing ascertainable? Is storage selection material? | Tabulate permitted missingness patterns including no dated treatment, unknown procurement, same-day ambiguity and unknown storage. The timing-known and OCT-only screens already fail as substitutes. No comparable refits. If precedence is mandatory stop. A missing flag is never a timestamp. |
| 3 · R3 | Can technical composition explain rankings? | Privately cross-tabulate class support by site, workflow and storage. Flag absent classes, complete aliasing and concentration before fitting. Examine score distributions and paired errors by supported stratum. For descriptive stratum rates propose ≥20 per relevant class plus disclosure clearance and widths. If fewer, withhold rates. A support floor is no privacy waiver. |
| 4 · R3 | Would dominant sites drive the result? | If separately approved, omit each of the five largest development sites in turn from existing out-of-fold summaries as an influence check, ordering by count with deterministic ties. Retain full support rules for comparable estimates. Remaining scores still use fits exposed to those sites. A distinct transport challenge needs site-disjoint refitting, class support and approval. No extrapolation where site and outcome cannot be separated. |
| 5 · R5 | Are different score scales driving the paired ranking? | For each model and seed compute Σ(PₖNₖ AUROCₖ)/Σ(PₖNₖ) on the same folds, with positive and negative counts Pₖ and Nₖ. Compare MLP minus elastic net with the pooled difference. Report both and flag sign changes or ties. A disagreement blocks a stable ranking claim. Do not recalibrate on held-out labels. |
| 6 · R5–R6 | Does development instability dominate? | Show paired fold and seed distributions and convergence logs. Before inferential use plan repeated grouped outer splits with full refitting, inner selection and paired seeds and graphs. Summarize instability descriptively. Validate any inferential method under realistic dependence by simulation. A failed planned fit invalidates its complete comparison. |
| 7 · R7 | Is separation effective? | Require independent lineage replay, validation perturbation, participant overlap denial, invalid-label and axis rejection, contaminated artifact rejection and independent output recalculation. A failure, skipped required check or unauthorized output blocks use. |

## Interpretation rules

The thresholds above are review proposals where the contract is silent. Review any contrast reversal, change exceeding the supervisor's prespecified meaningful margin or material loss of support. Preserve null and conflicting results. Document unavailable checks as limitations. If a primary assumption fails, stop that claim even if an easier secondary comparison succeeds.

No correction can recover absent chronology from these aggregates. No site sensitivity can establish external validity. An independently sourced, comparably adjudicated cohort and prespecified evaluation would be required for that claim.


## Prespecified decisions needed for R2–R6

1. Keep ascertainment, exclusion, site, preservation and workflow diagnostics separate from model inputs. A metadata-only comparator would require a separately authorized diagnostic policy. Do not feed metadata through the expression allowlist. A design-only review can first check whether both outcomes even occur within strata.
2. For a stratum with no class contrast, report the diagnostic as unavailable. If estimable, show within-site concordance weighted by available positive–negative pairs and its population coverage, using comparable scores within each validation fold where feasible. Report the loss of support. This conditional question differs from holding a whole site out. If only pooled performance is favorable, restrict the claim to the observed mixture and investigate technical proxies.
3. For timing, bound conclusions under retained unknowns and a stricter documented subset. Where admissible and adequately supported, separately assess possible treatment contamination and variant exclusions under reviewed definitions. Recompute participant and fold support *before* any alternate fit. If a sensitivity cannot meet the primary design floor, preserve the limitation and report no comparable estimate.
4. Lock the sign, tie and clinical or scientific relevance rules before scores. A shift across the chosen margin, inconsistent directions or dominance of one technical stratum must appear in the abstract-level interpretation. An unavailable sensitivity leaves its assumption unverified. Do not use repeated splits to search for a favorable seed. No sensitivity permits opening the independent test.
