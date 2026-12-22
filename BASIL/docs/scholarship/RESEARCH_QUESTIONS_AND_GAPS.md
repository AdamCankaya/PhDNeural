# Research questions and evidence gaps

These are proposed writing decisions for review. Agent 05 and the investigator retain statistical decisions.

| Question | Missing evidence | What would resolve it |
|---|---|---|
| Can archived expression distinguish recorded AJCC 7 nodal categories? | Assay eligibility, timing and pathology decisions, precision | Audited retrospective cohort, paired elastic net and fixed MLP development estimates, conditional uncertainty |
| Does biological membership improve on sparsity? | Trial-level evidence that graphs differ in membership while other opportunities match | Paper 1 D minus C, graph diagnostics, multiple valid randomizations and approved uncertainty |
| Does feedback improve retention choices? | Explicit search operator and proof that it differs from ordinary tuning | E minus D plus equal-budget fixed fractions and an adaptive randomized prior |
| Are gains reproducible across tasks? | Prespecified eligible studies and complete failure accounting | Independent within-study effects, heterogeneity and exclusions, with no pooled disease classifier implied |
| Are interpretations stable? | Independent reference and degree-aware null | Compare rankings across seeds, graph draws and annotation perturbations, then seek orthogonal validation |

## Proposed operational definition

Let G be the eligible prior edge set after mapping assay features. For candidate edges H with fixed size B, record overlap |H ∩ G| and the denominator used for retention. Dividing by B measures the share of candidate edges drawn from the prior. Dividing by |G| measures coverage of the original prior. These can differ markedly. Record both when defined and decide the optimized quantity before implementation. If either denominator is zero, stop that comparison. Confirm that strict D and each fixed fraction are reachable under degree, hierarchy and connectivity constraints. Declare changes in reachable support across folds.

A meaningful advantage requires a prespecified direction, minimum effect and uncertainty rule. If an adequately precise E versus D comparison excludes the required gain, reject the specified benefit for that setting. If real and randomized adaptive priors perform similarly, biological attribution is unsupported even when E improves over D. A wide interval or infeasible graph leaves the question unresolved. Do not label this equivalence without a justified equivalence design.
