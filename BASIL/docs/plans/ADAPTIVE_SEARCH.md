# Adaptive biological constraints · Five-track algorithm plan

**Status** — Proposed method. Develop A–D in Summer 2027, E in Fall 2027 and freeze before independent evaluation. [Integrity gates](RESEARCH_INTEGRITY.md) precede every research run. [One framework](SHARED_FRAMEWORK.md) trains a fresh set of models for each disease.

## 1. Falsifiable contribution

Learn how much curated connectivity to retain in a pathway layer while holding the number of active edges fixed. The primary question is whether validation-selected retention improves on a strict mask under the same resource budget. A separate question is whether the identity of the pathway annotations matters once sparsity is controlled. The two questions can have different answers.

Compare with [BioNAS](https://arxiv.org/abs/1909.00337), [AMBER](https://www.nature.com/articles/s42256-021-00316-z), [P-NET](https://www.nature.com/articles/s41586-021-03922-4) and the [randomized pathway benchmark](https://pubmed.ncbi.nlm.nih.gov/42561153/). Document the precise distinction from existing adaptive or partially constrained methods during S1. Treat novelty as a hypothesis until that review is complete.

## 2. Five tracks and their controls

| Arm | Implementation | Intended comparison |
|---|---|---|
| A · Classical | Tune elastic net and tree ensembles inside the same development folds. Include a simple prevalence reference. | Does a neural model justify its additional cost? |
| B · Dense NAS | Search the depth, width, skip connections and activation of an unconstrained network. Include a fixed MLP outside the search. | Dense reference under the same compute ceiling |
| C · Random sparse NAS | Rewire the curated bipartite graph independently of outcomes. Preserve dimensions, row and column degrees, edge count and feature coverage. Freeze a random graph per replicate before topology search. | D minus C measures information in curated membership |
| D · Hard biological NAS | Freeze curated connectivity while searching the same downstream design as C. Include a fixed pathway network. | D versus the fixed model measures the incremental value of NAS |
| E · Adaptive biological NAS | Jointly search prior retention and downstream topology within each study. Retain the same active-edge count and degree constraints as C and D. | E minus D is primary. E minus an adaptive randomized prior controls added flexibility. |

Run the adaptive randomized-prior control as an ablation of E, using the same proposal counts and retention grid with a rewired prior as its starting point. It is not a sixth primary track. Pair splits and training seeds. Do not select favorable random masks based on outcomes.

## 3. Representation and objective

1. Version the assay-to-gene mapping and pathway release. Distinguish curated membership from regulatory direction. Log ambiguous, excluded and unmapped features. Keep the same feature universe for all arms and report a sensitivity analysis for features outside the prior.
2. Let P be a binary gene-by-pathway incidence matrix with m positive entries. For candidate M require the same row sums and column sums as P. Reject mismatched identifiers, empty graphs, duplicate edges, invalid dimensions and unreviewed isolated features.
3. Define realized retention r(M) = |edges(M) ∩ edges(P)| / m. D uses P. C samples a degree-preserving random graph, which may retain some original edges by chance. Do not claim that zero overlap is achievable.
4. Generate E candidates using degree-preserving edge swaps. For two existing edges (i,a) and (j,b), propose (i,b) and (j,a) only when absent and valid. Measure realized overlap after every accepted swap. Include the strict prior and a development-only grid spanning feasible overlap. Bound attempts, record unreachable bins and reject duplicates. Do not assume a fixed number of swaps corresponds to a retention value.
5. For each graph and downstream topology, compute the mean prespecified validation score across inner folds, with metric direction fixed in the protocol. Optimize that score subject to valid graph, cumulative compute and memory constraints. Use a predefined tolerance, then lower cost and a deterministic candidate key to break ties. Keep runtime and attribution as separate outcomes. Avoid selecting the winner across unrelated metrics.
6. Adapt by allocating the remaining trials to promising retention intervals after an equal initial allocation across feasible bins. Use a prespecified exploration fraction, deterministic proposal sequence and stopping rule. Tune this policy on simulations or development folds only. Compare with uniform allocation and fixed-retention ablations at the same total budget.

A masked layer uses the effective matrix W multiplied elementwise by M on every forward pass. Verify zero effective weights and zero forbidden gradients after optimizer steps and checkpoint restore. Report stored parameters, active connections, peak memory and measured latency separately. A dense implementation with zeroed entries may provide no runtime speedup.

## 4. Evaluation pseudocode

~~~text
for each approved disease and outer partition:
    reserve evaluation IDs and group inner splits by person
    build training-only feature maps and version the prior
    for each paired seed and arm:
        start fresh sampler, model state and resource ledger
        reserve equal neural search limits, including mask selection
        while budget remains and a legal candidate exists:
            propose topology and permitted retention using prior inner scores
            for each inner split:
                fit transforms on training IDs, align masks by feature ID
                train from a fresh initialization, score validation IDs
            log proposals, realized graph, fold scores, cost and failures
            update sampler using inner validation results only
        select using the frozen objective and tie rule
        refit transformations and architecture on development IDs
        seal model, prior, manifest and prediction specification
    evaluate frozen models once on reserved IDs at the approved analysis stage
    store paired predictions under the applicable data agreement
~~~

For nested evaluation repeat selection inside every outer fold. Do not optimize the search policy from outer scores. If feature selection is fold-specific, construct each matching graph on that fold’s training feature set. Compare realized budgets within that fold. If a valid matched graph cannot be made, report the control as infeasible.

## 5. Proposed implementation and verification

| Component | Work | Acceptance test |
|---|---|---|
| src/biology | Prior loader, feature index, swap sampler and graph hashing | Same-seed replay, degree preservation, no duplicates, small and unswappable graphs, coverage and overlap reports |
| src/models | Fixed dense, hard mask, randomized mask and adaptive builders | Exact shapes, valid output domains, forbidden gradients, checkpoint equivalence and retention-one equivalence to D |
| src/search | Candidate space, budget ledger, adaptive controller, retry and resume policy | No test labels in suggestions, deterministic ties, bounded failed trials, interrupted resume matches uninterrupted order |
| src/evaluation | Paired prediction tables, calibration, uncertainty and cost curves | Synthetic null, shuffled-label check, no patient overlap, identical folds and independent per-study states |
| experiments | Versioned configurations, trial logs and environment | Rebuild all reported plots from stored authorized summaries |

Profile CPU/GPU time on BRCA before scaling. Start with a small search pilot, then freeze identical compute ceilings, trial caps, stopping policies and seed counts for B–E. Charge failed trials and preprocessing consistently. Report completed trials, device, total elapsed work and best validation score versus cumulative cost. Add a capacity-matched dense sensitivity run where feasible. Separate fixed-model and classical tuning costs. Derive graph generation and training complexity from measured proposals, accepted swaps, graph storage and candidate fits.

## 6. Research outputs and stop conditions

- S1–S2 · Predefine primary effects, precision targets and paired inference. Validate controls and release BRCA development tables for Paper 1. Stop if labels leak, graphs collapse or the budget favors a track.
- S3 · Replicate E on the next eligible disease. Report retention distributions, learning curves at eligible fractions of training subjects and sensitivity to incomplete priors. Distinguish gains from extra tuning. Submit Paper 1 by 15 November 2027.
- S4 · Freeze search policy, seeds, endpoints and approved cohorts. Train each independently. Submit the method manuscript by 15 April 2028.
- S5 · Use paired patient-level uncertainty, calibration, direction-adjusted effects and prespecified multiplicity handling. Check attribution stability against randomized controls and independent evidence. Avoid pooling incompatible endpoints or treating repeated seeds as new patients. Submit the replication manuscript by 15 August 2028.
- S6 · Archive tested software, formulas, manifests, approved results and limitations. Report null or negative findings. No biological advantage is required for completion.
