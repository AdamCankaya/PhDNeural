# Investigator checklist for secondary use of TCGA-BRCA

**21 December 2026 · For institutional review · All determinations pending**

The project has verified open access and obtained investigator direction to use existing private storage for the audit. No institutional exemption, approval, agreement, external submission or authorization for research training has been recorded. The institutional reviewer determines applicable requirements. Keep sensitive references and signatures in the institution's approved record system.

## Scope to present

The [scientific review](../../experiments/brca/A2_SCIENTIFIC_REVIEW.md) describes a retrospective comparison of archived primary tumor expression with the recorded AJCC 7 nodal category. The [source register](brca_access_register.md) covers public GDC release 46.0 clinical and biospecimen responses and open STAR quantifications. Private materials include case and specimen keys, clinical records, measurements, source receipts, exclusions and manifests. Later research could create partitions, fitted transformations, checkpoints and individual probabilities. No participant contact, reidentification, external record linkage, return of individual results or clinical deployment is proposed.

## Decision record

For each row record the responsible reviewer, determination, conditions, approved scope, effective and expiry dates, record reference and triggers for re-review. Empty boxes indicate unresolved decisions. If a requirement does not apply, record who made that determination and on what basis.

| Pending | Responsible reviewer | Evidence or action required |
|---|---|---|
| [ ] | Investigator and data steward | Confirm the project, release, open access flags, institutional affiliation, roles, countries of access, funded scope and permitted secondary uses. Review source-specific policies, consent limits and any agreements. Exclude controlled assets and stop on a changed access designation. |
| [ ] | Ethics office or IRB | Determine applicable jurisdiction, whether this activity constitutes human-subjects research and whether review, exemption or another formal determination applies. Include data fields, linkage potential and disclosure plan. Obtain the written outcome before advancing. |
| [ ] | Privacy office | Review identifiability of coded genomic, diagnosis, site and timing information together. Document minimization, authorized recipients, incident response, onward transfer limitations and any required privacy assessment. Prohibit attempts at reidentification. |
| [ ] | Security and storage owners | Approve physical or cloud location, encryption in transit and at rest including backups, key custody, access logging, account separation, permissions, recovery and monitoring. Verify both directions of isolation for folders, mounts, temporary files, caches, artifacts and exports. Git exclusion alone provides no access control. |
| [ ] | Records manager and investigator | Define the retention start, duration, review date, archive custodian, versioning, backup restore tests, legal holds, revocation handling and authorized disposal method including replicas. Preserve current evidence. This checklist initiates no deletion. |
| [ ] | Investigator and collaborators | Confirm permissions separately for internal review, committee demonstrations, publication, model distribution and any external transfer. Route users to GDC rather than mirroring patient-derived material. Review licences and agreements before sharing code or assets. |
| [ ] | Disclosure reviewer | Approve thresholds and complementary suppression for small cells, linked totals, site breakdowns and repeated releases. Inspect tables, figures, tooltips, dashboards, metadata and downloadable files together for differencing. Remove keys, individual probabilities, clinical rows, private manifests and paths. The audit's ten-count display floor alone cannot clear a release. |
| [ ] | Corresponding author | Acknowledge the TCGA Research Network in all relevant outputs. Record GDC project, release, retrieval date, assay workflow, software and sources. Check journal, funder and institutional acknowledgement and reporting rules. |
| [ ] | Investigator, Integration and independent reviewer | Verify endpoint and policy freeze, exact run authorization, audited source replay, patient isolation, leakage tests, approved preprocessing, access denial, provenance through export and the private run audit. Recheck authorization and disclosure before release. |

## Authority and limits

- [GDC access processes](https://gdc.cancer.gov/access-data/data-access-processes-and-tools) distinguish unauthenticated open data from controlled data requiring separate authorization.
- [GDC analysis policies](https://gdc.cancer.gov/analyze-data/data-analysis-policies) bar reidentification across access categories. GDC generally permits analysis and publication of open data. Institutional conditions and the project's stricter disclosure and redistribution controls remain separate.
- [NCI TCGA guidance](https://www.cancer.gov/about-nci/organization/dcb/research-programs/past-programs/tcga) requests acknowledgement of the TCGA Research Network. Suggested wording for review is “This study used data generated by the TCGA Research Network.”
- Where applicable, consult [HHS human-subject protection regulations](https://www.hhs.gov/ohrp/regulations-and-policy/regulations/45-cfr-46/index.html) and the [OHRP guidance on coded information](https://www.hhs.gov/ohrp/regulations-and-policy/guidance/research-involving-coded-private-information/index.html). The latter predates the revised Common Rule. Have the institution determine the current applicable framework, including local requirements. Public access alone cannot settle that determination.
- [Project integrity requirements](https://github.com/AdamCankaya/PhDNeural/issues/520) apply independently of technical access. Keep research execution blocked while evidence is incomplete, stale or unverifiable.

**Institutional determination, ethics reference, security sign-off, disclosure conditions, expiry and run-specific authorization are all pending.**
