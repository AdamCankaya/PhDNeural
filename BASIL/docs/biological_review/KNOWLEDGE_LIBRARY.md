# Biological knowledge library · public source checks

Sentinel 04 · 2026-12-24 UTC. These are scoped public web probes, separate from Athena’s independent inventory and Iris’s runtime. **Every Iris route is UNAVAILABLE in this session** because no isolated session was demonstrated. Recheck each in that environment. Record VERIFIED only for an observed operation, AVAILABLE THROUGH AUTHORIZED WEB RETRIEVAL for a reachable indexed source, CONFIGURED BUT UNVERIFIED for an untested configured route, REQUIRES HUMAN AUTHORIZATION for an identified access restriction, or UNAVAILABLE for no usable route.

| Resource | Sentinel status | Evidence and limit |
|---|---|---|
| [PubMed PMID 23000897](https://pubmed.ncbi.nlm.nih.gov/23000897/) | AVAILABLE THROUGH AUTHORIZED WEB RETRIEVAL | Indexed title, abstract and DOI 10.1038/nature11412. Direct page challenged the browser. |
| [PMC3465532](https://pmc.ncbi.nlm.nih.gov/articles/PMC3465532/) | AVAILABLE THROUGH AUTHORIZED WEB RETRIEVAL | Indexed PDF excerpt. Direct page challenged the browser. Full text not independently read. |
| [Europe PMC](https://europepmc.org/article/MED/23000897) | UNAVAILABLE | Direct article retrieval failed. [Service documentation](https://dev.europepmc.org/RestfulWebService) indexed. Retry before claiming primary access. |
| [NCI GDC dictionary](https://docs.gdc.cancer.gov/Data_Dictionary/) | VERIFIED | Documentation page retrieved. Pin release and variable definition separately. |
| [NCI Thesaurus](https://evsexplore.semantics.cancer.gov/evsexplore/) | AVAILABLE THROUGH AUTHORIZED WEB RETRIEVAL | Vocabulary portal indexed. Verify specific code, version and historical validity. |
| [NCI TCGA](https://www.cancer.gov/ccg/research/genome-sequencing/tcga) | VERIFIED | Program documentation retrieved. No participant or cohort evidence. |
| [Crossref](https://www.crossref.org/documentation/retrieve-metadata/rest-api/) | VERIFIED | Metadata service documentation only. Check DOI and update relations separately. |
| [STROBE](https://www.equator-network.org/reporting-guidelines/strobe/) | VERIFIED | Reporting guidance page retrieved. Verify applicability to the design. |
| [TRIPOD+AI](https://www.bmj.com/lookup/doi/10.1136/bmj-2023-078378) | AVAILABLE THROUGH AUTHORIZED WEB RETRIEVAL | Publication indexed. Review scope before applying. |
| [KEGG PATHWAY](https://www.genome.jp/kegg/pathway.html) and [Open Targets](https://platform-docs.opentargets.org/) | VERIFIED | Directory and documentation only. No annotation or mechanistic claim verified. |

For each material claim record original identifier, retrieved version and date, correction/retraction search, peer review status, directness and access depth, disease population, specimen, era, endpoint, counterevidence and limits in [evidence](EVIDENCE.md) and [claims](CLAIMS.md). Separate observations, interpretations and alternatives. Mark unsupported claims **HYPOTHESIS / UNVERIFIED** and ambiguity **ESCALATE: needs-human-decision**. No clinical inference from software behavior. Consult [gaps](KNOWLEDGE_GAPS.md), [learning plan](LEARNING_PLAN.md) and [advisor questions](ADVISOR_QUESTIONS.md).
