# Citation verification ledger

Checked on 2026-12-21. Open both library files as UTF-8 to preserve author names such as Liò. The [matrix](evidence_matrix.csv) is the record-level ledger. A key resolves to one [BibTeX entry](references.bib) and one evidence row.

| Source route | Count | Boundary |
|---|---:|---|
| Europe PMC plus Crossref | 18 | Matched DOI, normalized title and publication year. Retained indexed author forms, including the TCGA consortium. |
| Publisher and Crossref | 2 | AMBER and elastic net. |
| JMLR journal records | 2 | Used volume and article number with permanent URLs. No DOI asserted. |
| arXiv | 1 | BioNAS is cited as a preprint. DataCite identifier checked on the repository record. |

**Reading depth.** No complete critical full-text reviews. Twenty records rely on abstracts, one on selected guideline passages (Collins2024) and two on abstracts plus selected methods and results (BioNAS and Caranzano2026). Metadata checks do not verify every methodological detail. Reassess before submission.

Europe PMC links the TRIPOD+AI statement to [BMJ q902](https://www.bmj.com/content/385/bmj.q902), a correction to affiliations. The index also linked preprints for P-NET and MOFA. Retain their journal articles. No comprehensive post-publication integrity screen has been completed. Before reuse consult Crossmark where available, PubMed linked notices, publisher version histories and current preprint status. Resolve disputed findings through 05 and the investigator.

## Checks for each revision

Parse BibTeX in UTF-8 and read the CSV with a CSV parser. Require nonempty fields, unique keys, normalized titles, DOI values where asserted and stable identifiers. Compare title, year, author list, venue, DOI and URL by key after unescaping BibTeX. Resolve every Markdown citation and local target. Confirm access depth, publisher status and dates. Verify every numerical result at the original table before quoting it. Use the [appraisal](literature/APPRAISAL.md) for claim-level exceptions. No published effect size is a BASIL estimate.
