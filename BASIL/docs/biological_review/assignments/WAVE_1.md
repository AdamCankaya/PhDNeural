# BRCA Review Wave 1 — Prepared Handoffs

[Live assignment status and evidence](../BRCA_REVIEW_TRACKER.md) · Never infer receipt from a prepared request.

**Status:** Reusable assignment text. Consult delivery evidence before any resend. Preparation is not delivery or acknowledgement. Baseline: `7c0466b85024526f84eb38ba2ebbc383ad1de287`. Common source index: [BRCA review source manifest](../evidence/BRCA_REVIEW_SOURCE_MANIFEST.md). Use authorized public project documentation only. Return findings to Sentinel through the recipient’s authorized channel. Do not post to GitHub on Sentinel’s behalf. Do not use patient data, perform experiments, change definitions, train models, inspect sealed results, alter partitions, exercise dispatch, or presume custody. Preserve independence and existing work. Status must be recorded from actual evidence.

## BRCA-REV-002
Athena — preliminary scientific resource verification

Please independently inventory available public scientific resources for the planned BRCA biological review. Assess PubMed, PMC, Europe PMC, Crossref, NCI GDC Data Dictionary, NCI Thesaurus, TCGA documentation, applicable reporting guidance and biological annotation resources. Verify whether primary publications are accessible or abstract-only; identify publication, DOI/PMID, peer-review status, corrections and retractions. Assess terminology authority, historical classifications, evidence quality, source limitations and missing resources. Recommend a repeatable claim-to-source check. Keep this exercise separate from Iris’s objective-specific conclusions and your later formal evidence review. Do not direct Iris’s conclusions. Deliver a dated resource inventory, source links, access status (`VERIFIED`, `AVAILABLE THROUGH AUTHORIZED WEB RETRIEVAL`, `CONFIGURED BUT UNVERIFIED`, `REQUIRES HUMAN AUTHORIZATION`, or `UNAVAILABLE`), limitations, recommendations and exact next action.

## BRCA-REV-003
Clara — preliminary Iris governance and permission assessment

Independently assess the proposed Iris role and current effective state against approved governance, P0 and confidentiality requirements. Distinguish verified controls from documentation proposals and untested precautions. Check role separation, human authority, data access, external contact, registration, dispatch, repository permissions and what evidence a truly isolated read-only session requires. State whether any activity needs separate institutional or owner authorization. Do not contact outside authorities or grant permission. Deliver a concise evidence-linked assessment, mandatory versus recommended controls, unresolved dependencies and next action. Preserve independence for your later formal governance review.

## BRCA-REV-004
Atlas — factual BRCA provenance and endpoint briefing

Using existing authorized documentation and public aggregate evidence, report the stated data source, provenance and original clinical variable names and definitions; historical staging conventions; patient/specimen relationship; collection information; available clinical and pathology chronology; missing timestamps; eligibility and exclusions; cited aggregate counts; interpretation gaps; and access restrictions. Distinguish clinical event dates from archival or administrative dates. Cite each item to the common source manifest and source revision. Do not speculate, access restricted data, alter endpoint definitions or adjudicate biological meaning. Return a factual evidence table, explicit unknowns and next action.

## BRCA-REV-005
Ada — factual assay and preprocessing briefing

From existing authorized documentation and implementation records, identify in-scope and future omics; measurement units and representation; stated preprocessing and missingness; patient/specimen alignment; batch and processing concerns; leakage safeguards; interpretive assumptions; and discrepancies between documented and implemented behavior. Label each as documented, proposed or unverified and cite files/revisions in the common source manifest. Do not fit transformations, access unauthorized records, modify pipeline/splits or approve interpretation. Return a concise evidence table, discrepancies and next action.

## BRCA-REV-006
Max — factual computational methodology briefing

Summarize the documented BRCA question and prediction objective; baseline definitions; model comparison; Spring feasibility versus Paper 1; pathway-informed model and matched controls; measurement assumptions; evaluation and split restrictions; what comparisons can establish and cannot establish; and open biological/statistical interpretation. Cite authorized project documentation and the common source manifest. Do not train, change models or partitions, inspect sealed evaluation, or infer biological validation. Return a factual comparison table, limitations, open questions and next action.

## Return record

For each handoff Sentinel records separately:

- Prepared, delivered, acknowledged, submitted and verified status with date and evidence link.
- Source revision and reviewed scope.
- Blocker, owner and exact next action.
- Whether any independent review or human decision is still required.

No response is not an acknowledgement. A prepared prompt is not evidence of delivery.
