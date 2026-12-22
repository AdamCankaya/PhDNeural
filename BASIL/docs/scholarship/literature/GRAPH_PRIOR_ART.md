# Graph prior-art: pathway and bipartite randomization

**Audit date:** 2026-12-21. Public-source review only; no patient data accessed. See the [synthetic replay](GRAPH_REPLAY.md).

## Search record

Searches run 2026-12-21: `site:academic.oup.com/bib/article/27/4/bbag425 randomization preserve degree shuffle`; `10.1093/bib/bbag425 supplementary randomization pathway sparsity equations`; `BiRewire 25161255 preserving alteration counts bipartite graph randomization method`; `Curveball algorithm bipartite graph randomization preserving degree sequence original paper`. Sources: Oxford Academic article and its linked public repository, PubMed/Oxford Academic BiRewire paper, official BiRewire documentation, and the MethodsX Curveball paper. Article text and public code/documentation inspected; no independent reproduction or restricted full text.

## Caranzano et al. (2026): method versus release

Caranzano et al., “Sparsity is all you need: rethinking biologically informed neural networks,” *Briefings in Bioinformatics* 27(4), bbag425, DOI [10.1093/bib/bbag425](https://doi.org/10.1093/bib/bbag425), PMID [42561153](https://pubmed.ncbi.nlm.nih.gov/42561153/), describe a feature-by-pathway binary matrix. Equations (4)–(5) preserve total association count and each pathway column sum (features per pathway). The text also asserts uniform sampling among configurations meeting these constraints. It does not constrain each feature/gene row sum, so per-gene pathway membership degree is not invariant under this stated null.

The prose algorithm collects 1-entries, shuffles, then redistributes while maintaining each column count. Elsewhere the paper discusses randomized model connectivity (including connections per neuron) and pathway-shaped inputs. Those model-specific transformations should not be assumed identical to the abstract incidence-matrix operation. The paper reports randomized counterparts for five feasible pathway-informed architectures with repeated stratified splits; model-specific supplementary settings remain unverified.

The linked [Pathway_Randomization repository](https://github.com/compbiomed-unito/Pathway_Randomization) exposes `Pathway_Randomization(original_array, mode, sparsity=None, seed=None)`. Its public [`Randomization_Function.py`](https://raw.githubusercontent.com/compbiomed-unito/Pathway_Randomization/f1dc2f466f11d390d527bcab780997212fc85685/Randomization_Function.py) has `row`, `column`, `global`, and `sparsity` modes. Under the stated orientation (features as rows, pathways as columns), column mode retains pathway sizes; row mode retains feature degrees; global mode retains only total ones; sparsity mode targets a density. This is source inspection, not evidence every published model experiment used the same function or that this release reproduces the runs. `main` is mutable: record a commit SHA and file hash before replication. The follow-up replay tests this function only.

A column-margin/density-matched null controls pathway sizes and sparsity but can change how many pathways each gene belongs to, potentially changing feature exposure and graph overlap. A both-margin null asks a stricter, different question: does pathway identity matter after holding pathway sizes and gene membership counts fixed? This is a sensitivity analysis and must not be attributed to Caranzano’s stated null. Both margins alone do not establish biological meaning or uniformity.

The uniformity claim needs operational detail: exact state space, algorithm, duplicate/forbidden-edge handling, feasibility conditions, and evidence for sampling coverage. Uniform independent selection of each column’s row subset at its fixed size would be uniform over that column-constrained state space; it would not imply uniformity over an additional model-specific restricted state space without proof. Function names and outputs do not establish this property.

## Both-degree precedents and implications

**BiRewire.** Gobbi et al. (2014), “Fast randomization of large genomic datasets while preserving alteration counts,” *Bioinformatics* 30(17):i617–i623, DOI [10.1093/bioinformatics/btu474](https://doi.org/10.1093/bioinformatics/btu474), PMID [25161255](https://pubmed.ncbi.nlm.nih.gov/25161255/), encode binary genomic event matrices as bipartite graphs and use Markov-chain switching. The abstract explicitly preserves patient-wise and gene-wise mutation rates. [Official documentation](https://saezlab.github.io/BiRewire/) describes preserving both node degree sequences. This is direct precedent for both-margin genomic bipartite rewiring, though its target is event matrices rather than gene-to-pathway priors or neural architectures. Chain burn-in, mixing and sample dependence remain relevant.

**Curveball.** Carstens, Berger and Strona (2018), “A unifying framework for fast randomization of ecological networks with fixed (node) degrees,” *MethodsX* 5:773–780, DOI [10.1016/j.mex.2018.06.018](https://doi.org/10.1016/j.mex.2018.06.018), describe bipartite Curveball trades preserving both node degrees and discuss uniform sampling properties. Later [fastball](https://academic.oup.com/comnet/article/10/6/cnac049/6885105) also targets fixed-degree bipartite sampling. Thus preserving both graph margins is not, by itself, a defensible BASIL novelty claim.

## Synthetic verification recommendations

State graph orientation, node sets, allowed edges, and intended invariants for each null. On small enumerable matrices compare reachable states and empirical frequencies to the exact state space; label exact versus approximate uniformity. Check row and column sums independently, binary/simple graph validity, forbidden/duplicate edges, total edges, seed replay, input immutability, sample diversity and original-graph retention. For MCMC, document burn-in, lag/independent chains and mixing diagnostics: a fixed swap count is not a uniformity proof. Check each model-specific mask/weight/shape transformation separately. These are engineering checks only; they establish neither biological validity nor patient-cohort independence or scientific benefit. Compare column-margin and both-margin nulls as explicitly different hypotheses.

## Supported and unresolved claims

Supported: Caranzano’s equations preserve total edges and pathway column sums; BiRewire and Curveball establish both-degree bipartite randomization precedent; the public Caranzano code has modes with different invariants. Unresolved: whether pinned release code reproduces all reported experiments; whether model-specific masks meet the uniformity claim; mixing/state coverage; any BASIL implementation’s behavior; and scientific comparisons. Resolve these by source pinning and synthetic verification, then approved experiments. This note does not claim BASIL superiority or that Caranzano’s results are invalid.

## References

- Caranzano, F. et al. (2026). [Sparsity is all you need: rethinking biologically informed neural networks](https://academic.oup.com/bib/article/27/4/bbag425/8753615). *Briefings in Bioinformatics*, 27(4), bbag425. DOI 10.1093/bib/bbag425.
- Gobbi, A. et al. (2014). [Fast randomization of large genomic datasets while preserving alteration counts](https://academic.oup.com/bioinformatics/article/30/17/i617/201366). *Bioinformatics*, 30(17), i617–i623. DOI 10.1093/bioinformatics/btu474.
- Carstens, C.J., Berger, A. and Strona, G. (2018). [A unifying framework for fast randomization of ecological networks with fixed (node) degrees](https://www.sciencedirect.com/science/article/pii/S2215016118301067). *MethodsX*, 5, 773–780. DOI 10.1016/j.mex.2018.06.018.
- Public implementation tested on synthetic fixtures: [Pathway_Randomization repo](https://github.com/compbiomed-unito/Pathway_Randomization) and [source](https://raw.githubusercontent.com/compbiomed-unito/Pathway_Randomization/f1dc2f466f11d390d527bcab780997212fc85685/Randomization_Function.py); pinned revision.
