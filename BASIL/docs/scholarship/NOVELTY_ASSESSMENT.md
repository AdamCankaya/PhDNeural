# Originality assessment

**Working judgment.** A broad claim to biological architecture search is contradicted by BioNAS. Even a well-controlled comparison of true and randomized pathways has direct precedent. The candidate contribution is an explicit rule for learning how much connectivity to retain, together with an evaluation that can separate useful prior information from sparsity and extra optimization. Its originality remains open.

| Dimension | Prior evidence and risk | What the dissertation must add |
|---|---|---|
| Search mechanism | BioNAS optimizes knowledge agreement and performance together [@BioNAS]. DNAS automates cancer expression architecture selection [@Sun2023]. | Specify state, proposal operator, objective, constraints, stopping rule, feasible transitions and cost. Show whether an existing controller can express exactly this search. |
| Biological information | PASNet and P-NET already encode biological structure [@Hao2018, @Elmarakeby2021]. | Record versioned edge construction, coverage and handling of unmatched genes. Separate membership from graph capacity. |
| Adaptation | A search over a scalar may be ordinary hyperparameter tuning. Hyperband already adapts resources [@Li2018]. | Show what feedback changes retention and when. Compare with an equally funded grid or random schedule and an adaptive shuffled prior. If equivalent, claim a controlled study. |
| Evaluation | Structure-matched annotation tests already challenge prior benefits [@Caranzano2026]. | Cross membership and adaptation using identical within-study partitions and comparable optimization. Report adverse results and search costs. |
| Multiple diseases | Molecular models and transfer learning already span cancer tasks [@Sevakula2019, @Sun2023]. | Estimate repeatability across independent studies. Avoid transfer claims without a source-to-target experiment. |
| Reproducibility | Reporting guidance already exists [@Collins2024]. | Demonstrate replay of search decisions, graph hashes, failed trials and audit lineage. Treat this as supporting evidence unless separately evaluated. |

## Most important threat

A high-retention solution can be a consequence of the proposal distribution. Enumerate reachable fractions on small graphs, log attempted and accepted edits and measure how often recovery of D is possible. Compare with a sampler that uses the same feasible support without feedback. If feedback buys nothing, describe retention as a tuned constraint. A larger search space by itself would remain a confounder.

## Prior-art screen

On 2026-12-21 a web search of Google Patents for `site:patents.google.com biological pathways constrained neural network pathway genes cancer prediction neural network masked patent P-NET` surfaced [US20240395361A1](https://patents.google.com/patent/US20240395361A1/en) through references to activity networks and P-NET. A second query, `site:patents.google.com "neural architecture search" "biological knowledge" genomics AMBER Zhang`, surfaced [CN115810392B](https://patents.google.com/patent/CN115810392B/en) on knowledge-graph gene sequence pretraining. Both are leads only. No claims chart, family search or legal assessment was performed. Screen claims, priority dates, citations and families with institutional support before any intellectual property assertion. No clearance inferred.

See [risks](NOVELTY_RISK_REGISTER.md) and [search limits](SEARCH_LOG.md).

## Follow-up assessment

[Prior work](literature/GRAPH_PRIOR_ART.md) already covers both-margin randomization. The [toy replay](literature/GRAPH_REPLAY.md) explains why matching density or pathway size alone can change feature exposure. A candidate contribution is a prespecified comparison of pathway identity under both constraints, crossed with adaptation under matched budgets. Establish feasibility and movement on each eligible graph before interpreting a null contrast. The [cohort audit](TCGA_COHORT_OVERLAP_REVIEW.md) also rules out counting publications as independent replications without further evidence.
