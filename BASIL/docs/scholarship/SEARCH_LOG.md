# Search log · 2026-12-21

Local calendar date, America/New_York. Queries below were entered into web search with source restrictions as shown. Keyed records are retained examples. Discovery also used the six existing Paper 1 bibliography entries as leads. The log records reproducible searches and selection, without estimating the total number of search results.

| Domain | Actual query | Selected evidence keys |
|---|---|---|
| A | `site:jmlr.org neural architecture search survey Elsken 2019` | Elsken2019 |
| B | `site:jmlr.org hyperband resource allocation Li 2018` | Li2018 |
| C E | `"Neural Architecture Search for Joint Optimization of Predictive Power and Biological Knowledge" BioNAS publication` | BioNAS |
| A H | `AMBER "An automated framework" genomics convolutional abstract site:nature.com` and `"btad654" cancer architecture search PubMed` | AMBER, Sun2023 |
| C D | `site:pubmed.ncbi.nlm.nih.gov "pathway" PASNet predicting patient survival` and `"biologically informed" "rewiring" adaptive learning pathways neural networks sparsity VNN relaxed constraints` | Hao2018, Elmarakeby2021 |
| E M | `biological priors informed neural networks randomized pathways cancer performance benchmark 2025 2026` | Caranzano2026 |
| F | `site:pubmed.ncbi.nlm.nih.gov "Multi-Omics Factor Analysis" Argelaguet` | Argelaguet2018 |
| G | `site:pubmed.ncbi.nlm.nih.gov Vabalas limited sample size machine learning` | Vabalas2019 |
| H L | `site:pubmed.ncbi.nlm.nih.gov deep representation learning transfer cancer gene expression cross disease TCGA autoencoder` | Sevakula2019 |
| I | `site:pubmed.ncbi.nlm.nih.gov neural networks elastic net classification gene expression benchmark cancer deep learning not outperform` and `site:academic.oup.com "Regularization and Variable Selection via the Elastic Net" microarray` | Dong2022, Zou2005 |
| J | `site:pubmed.ncbi.nlm.nih.gov TCGA 2012 comprehensive molecular portraits breast tumours` | TCGA2012 |
| J K | `breast cancer nodal status gene expression TCGA axillary lymph node prediction transcriptomic pubmed` | Li2023 |
| K | `site:pubmed.ncbi.nlm.nih.gov "lymph node" breast cancer RNA sequencing "gene expression" nodal status SCAN-B` | Dalton2025 |
| K | `"31340938" Dihge expression clinical nodal status discrimination` and `"PMC4322560" breast cancer node expression` | Dihge2019, Shriver2014 |
| N | `site:pubmed.ncbi.nlm.nih.gov Ambroise McLachlan selection bias gene extraction` and `site:pubmed.ncbi.nlm.nih.gov Varma Simon bias cross validation model selection` | Ambroise2002, Varma2006 |
| O | `site:bmj.com TRIPOD+AI 27 items checklists 2024` and `TRIPOD+AI erratum 2024 Collins bmj correction 078378` | Collins2024 and correction |
| P | `"10.1186/1471-2105-8-326" pooled cross validation AUC` | Parker2007 |
| Q | `site:pubmed.ncbi.nlm.nih.gov "synthetic data" clinical machine learning evaluation validation pitfalls synthetic real data` | Wahler2024, indirect only |

A–Q denote NAS, resource allocation, informed networks, pathway learning, constrained priors, multi-omics, small samples, representations, conventional comparators, TCGA-BRCA, nodal status, cross-disease studies, interpretability, leakage, reporting, evaluation and synthetic integrity, respectively.

## Retrieval and screening decisions

The retained set consists of 18 MED records plus AMBER and Zou2005 from publisher and Crossref records, giving 20 published DOI records. Two JMLR records and the BioNAS preprint bring the total to 23. The preprint has its own repository DOI. These are counts of retained citations, not counts of all hits.

- Focused methods check on 2026-12-21 using `site:academic.oup.com/bib/article/27/4/bbag425 "randomization" preserve degree shuffle sparsity rethinking biologically informed networks`. Read indexed publisher passages around equations 4–5 and Figure 4. Reviewed BioNAS PDF sections 3–4 selectively. Neither review covers all supplements or code.

- Rebuild the MED lookup at [Europe PMC](https://www.ebi.ac.uk/europepmc/webservices/rest/search) with `format=json`, `resultType=core`, `pageSize=30` and `SRC:MED AND (EXT_ID:40769086 OR EXT_ID:37137800 OR EXT_ID:31340938 OR EXT_ID:25551369 OR EXT_ID:42561153 OR EXT_ID:37934154 OR EXT_ID:11983868 OR EXT_ID:16504092 OR EXT_ID:31697686 OR EXT_ID:38626948 OR EXT_ID:23000897 OR EXT_ID:39176944 OR EXT_ID:36212148 OR EXT_ID:30558539 OR EXT_ID:29993662 OR EXT_ID:29925568 OR EXT_ID:17764577 OR DOI:10.1038/s41586-021-03922-4 OR DOI:10.1038/s42256-021-00316-z)`. Returned 18 MED records. AMBER was checked at the journal and Crossref.
- For the 20 published DOI records query `https://api.crossref.org/works/{doi}`. Use the publisher links and the JMLR and arXiv records in the matrix. See [verification](CITATION_VERIFICATION.md).
- Excluded secondary mirrors of BioNAS and AMBER. Kept MOFA as the foundational factor model and deferred MOFA+ (PMID 32393329) as a single-cell extension. Deferred imaging-only studies and survival endpoints as direct nodal comparators. GDC administrative links are source documentation. Patent queries and unadjudicated leads appear in [prior art](NOVELTY_ASSESSMENT.md).
- Screening was selective. Raw result lists and denominator counts were not retained. The 23 retained records are reproducible by ID, while the original ranking and exclusions cannot be reconstructed in full. Next pass should preserve per-record exclusion decisions prospectively.
