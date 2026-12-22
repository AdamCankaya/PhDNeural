# Targeted literature review protocol · S1

Version 1, 21 December 2026. This is a purposive, structured review. Discovery informed this protocol during the first pass. No prospective registration, exhaustive coverage, independent duplicate screening or meta-analysis is claimed.

## Questions

1. Which search procedures already optimize prediction and agreement with biological knowledge? Which change graph membership dynamically?
2. Under comparable resources, what distinguishes a pathway effect from sparse regularization, adaptive tuning or a favorable split?
3. How directly do published expression studies address recorded regional nodal status in archival breast tumors?
4. Which validation and reporting choices protect a small biomedical benchmark from leakage, optimistic selection and misinterpretation?

## Eligibility and discovery

Search public PubMed and PMC records, Europe PMC, Crossref, publisher sites, JMLR proceedings-style research articles and arXiv. Use the [log](SEARCH_LOG.md) for actual access routes and exact terms. No licensed indexes used. No lower date bound. Stop at the search date. Include accessible English reports of original methods, primary comparisons, informative negative results, methodological simulations, guidance and foundational surveys. Retain preprints explicitly when they bear on priority. Separate patents, policies and official author guidance from scientific findings.

At title screening require a direct contribution to a question or a necessary comparator. At abstract screening require an identifiable design and task or a specific methodological recommendation. Exclude marketing summaries, unverifiable citations, duplicate versions, unrelated endpoints without a transferable method and results available only through unsupported secondary claims. Never infer results from titles. Mark a study with a different task as indirect even if it uses TCGA. For inaccessible papers retain only supportable abstract-level claims.

## Reproduction and appraisal

1. Re-run each log query, preserving dates, platform, exact query, stable IDs and the decision reason. For this seed set reproduce the final inclusion set with the pinned IDs. Search ranking can change.
2. Normalize DOI case and URL prefixes. Match PMID, then normalized title, first author and year. Link preprints to journal versions and prefer the final version for findings. Keep related method extensions distinct. Check overlapping datasets separately from duplicate publications.
3. Extract bibliographic identity, status, domains, method, dataset, outcome, limitation, application, access depth and check date into [the matrix](evidence_matrix.csv). Use the same key in [BibTeX](references.bib). Retain no restricted full text.
4. Assess directness, comparator fairness, independent unit, leakage protection, tuning budget, outcome timing, missingness, uncertainty, external evidence and reproducibility. Mark unreported details unknown. A method precedent establishes feasibility or priority only. The [critical appraisal](literature/APPRAISAL.md) prioritizes the strongest claims.
5. Before manuscript use, recheck publisher corrections, retractions, version linkage and methods. Have a second reader resolve disagreements with the investigator and 05. Date subsequent amendments and preserve adverse evidence.

Stop the seed pass when each domain has a relevant source and key contrary evidence is represented. This stopping rule limits breadth. Expand by backward and forward citation tracking, conference proceedings, additional languages and focused graph-learning queries before claiming a gap.
