# Alternative designs for the April decision

[Inputs and sources](README.md) · [Support calculations](BRCA_SAMPLE_SIZE_AND_POWER.md) · [R1–R6](SCIENTIFIC_RISK_REGISTER.md)

Compare alternatives before model results. The reported screens overlap. Costs are judgments about adjudication, software and review effort relative to the current plan. None changes the approved scope.

| Candidate and scientific meaning | Feasibility and statistical support | Leakage, reproducibility and interpretation | Dissertation fit, cost and April impact |
|---|---|---|---|
| AJCC 7 recorded regional pN | 401 reported, five folds feasible by count | One edition and deterministic RNA rule. Ascertainment, timing and batch remain uncertain. | Best current starting point for retrospective methods if accepted. Least additional engineering. |
| Original AJCC 7 overall stage I–IV | 402 matched. Stage IV fails fold support. Stage I projects 48 development participants. | Composite of T/N/M. Requires a locked ordinal or multiclass metric and exclusion of stage components. | Broad anatomic relevance but weak class precision. More evaluation work without resolving the rare class by April. |
| Collapse overall stage to earlier versus later | No reviewed cut point or complete binary support assessment | Different T/N/M profiles can share a group. Choosing a boundary to rescue counts changes meaning. | Moderate redesign. Defer unless a prespecified scientific boundary warrants new review. |
| Harmonize editions 6 and 7 for pN | 833 hypothetical matches, 412/421. Larger support could improve precision. | Requires a pathology crosswalk, era and workflow assessment and concordance checks. Pooling by similar strings is unsafe. | Same broad aim, high adjudication cost. Revisit only if precision needs justify delay. |
| Restrict to OCT or verified timing | OCT 89/117 yields 71/93 development. Verified procurement alone is far below support. | Reduces one uncertainty while selecting a different subset. Known procurement alone does not prove baseline availability. | Useful feasibility challenge. Neither can replace the primary comparison at current floors. |
| Exclude isolated-cell or molecular variants, or N1mi | Support after each restriction unknown | Tests boundary dependence. Removing N1mi does not guarantee that all remaining positives have large deposits. | Low definition cost, conditional diagnostic only. Retain original classes without relabeling. |
| Local T extent or independently assayed receptor class | No adjudicated screen or precision estimate | T requires a clinically motivated boundary. An RNA-derived subtype label risks direct circularity. Separate assay provenance essential. | Changes the scientific target and contracts. High review cost with no established April benefit. |
| Fixed-horizon survival | Published screening projection leaves 928 unresolved at five years | Censoring, time origin and competing events need a new design. Deleting uncertain follow-up selects on future knowledge. | Outside the current retrospective comparison. No April substitution. |

## Evaluation choices

Keep a single sealed internal test and prespecified grouped outer folds for development. This preserves a future check at the cost of imprecise test estimates. Using all 401 in repeated nested cross-validation could increase training support and characterize instability but removes that independent check and conflicts with #492. Do not repurpose it.

A held-out center is a stronger distribution-shift challenge than random participants. Its target differs, class support may fail and performance can depend heavily on the chosen center. Treat a prespecified development-only center challenge as optional under review. External replication with independently ascertained labels would be more persuasive for transport. It is beyond the April deliverable. If a required timing or support condition fails, report infeasibility and retain the decision record.
