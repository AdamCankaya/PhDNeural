# TCGA-BRCA open data access and preservation register

**Agent A · 21 December 2026 UTC · release 46.0 (10 August 2026).** This live audit supersedes the [initial socket-denied attempt](https://github.com/AdamCankaya/PhDNeural/blob/21e79d29184f12a155ef610e5b8a0ea7cfd2e643/BASIL/docs/data/brca_access_register.md). The later authorized session reached the public API. The operator approved the existing ignored BRCA storage area and retrospective scope subject to clinical review. No institutional approval is inferred.

[Inventory and flow](brca_inventory.md) · [Source dictionary](brca_dictionary.md) · [Feature register](brca_feature_register.md) · [Endpoint](../../experiments/brca/endpoint.md) · [Research plan](../plans/RESEARCH_PREVIEW_2027-04-30.md)

## What was requested

| Public source | Request and evidence retained privately |
|---|---|
| [GDC status](https://api.gdc.cancer.gov/status) | Release, service revision, UTC receipt time and SHA-256. Recheck release while collecting metadata. Never resume incomplete pages against a different release. |
| [TCGA-BRCA](https://portal.gdc.cancer.gov/projects/TCGA-BRCA) via [cases](https://api.gdc.cancer.gov/cases) | project.project_id in TCGA-BRCA. Clinical and biospecimen fields only. Five pages of up to 250 sorted by case_id ascending. Open search without credentials. |
| [Files](https://api.gdc.cancer.gov/files) | cases.project.project_id in TCGA-BRCA and access in open. Aggregate size 0 with data_category, data_type and access facets. The access facet can show alternate filter totals. Only the open bucket is checked against pagination and category totals. No controlled file records requested. |
| Open molecular inventory | Add data_type in Gene Expression Quantification and analysis.workflow_type in STAR - Counts. Five pages of up to 250 sorted by file_id ascending. Require open released RNA-Seq TSV records and exact project. |
| [Download endpoint](https://docs.gdc.cancer.gov/API/Users_Guide/Downloading_Files/) | GET /data/{file_id} only for primary-linked open STAR files. Retain the original TSV bytes under the UUID and preserve source file name, advertised bytes, file version, workflow, release span, GDC MD5, local SHA-256, origin and verification status privately. |
| [GDC dictionary](https://docs.gdc.cancer.gov/Data_Dictionary/viewer/) | Retain case, diagnosis and sample JSON from /v0/submission/_dictionary with SHA-256 receipts. Check required properties and observed values. |

The [query implementation](../../src/data/adapters/brca/snapshot.py) defines every projected field and filter. The [GDC search protocol](https://docs.gdc.cancer.gov/API/Users_Guide/Search_and_Retrieval/) uses JSON responses with from and size. Resume original pages only when URL and digest agree. Reject changing totals, missing or duplicate UUIDs, unexpected warnings and conflicting project or access. GDC returned version and data_release even while warning that these two fields were unrecognized in the projection. This specific pair is tolerated in either order. Their values describe a file, distinct from the API snapshot release.

## Use and disclosure

- [GDC access conditions](https://gdc.cancer.gov/access-data/data-access-processes-and-tools) permit unauthenticated access to open records. This work uses no token or controlled data. [GDC analysis policies](https://gdc.cancer.gov/analyze-data/data-analysis-policies) prohibit reidentification. Check project agreements and institutional requirements separately before publishing or sharing results.
- Acknowledge the [TCGA Research Network](https://www.cancer.gov/about-nci/organization/dcb/research-programs/past-programs/tcga) in all presentations and manuscripts and cite the project, release and pipeline. Direct others to GDC for source files. This project authorizes no public mirroring of raw data.
- The private area is ignored by BASIL/.gitignore. Git exclusion alone does not establish access controls, encryption, retention policy, ethics determination or redistribution rights. The investigator must confirm applicable institutional requirements. No records, IDs, individual predictions, private manifest or credentials belong in issues, papers, Git or public CI.
- Release only reviewed high-level counts. The CLI accepts an explicit list of integer fields and suppresses the complete label block if any class has fewer than ten observations. This is a local precaution. Review complementary cells, site strata and differencing across tables before dissemination.

## Reproduction and storage

Run from the repository root in an authorized foreground session. Choose a new lower-case snapshot name for a new release or changed query. Use the existing name only to resume unchanged acquisition or replay that snapshot.

~~~powershell
git check-ignore -v BASIL/data/tcga/BRCA/research/a1-20261221/audit.json
.\.venv\Scripts\python.exe BASIL/scripts/audit_brca_preview.py inventory --snapshot a1-20261221
.\.venv\Scripts\python.exe BASIL/scripts/audit_brca_preview.py acquire --snapshot a1-20261221
.\.venv\Scripts\python.exe BASIL/scripts/audit_brca_preview.py replay --snapshot a1-20261221
~~~

The [entry point](../../scripts/audit_brca_preview.py) writes only below the approved private research directory. Inventory retains JSON responses, URL receipts and metadata.json. Acquire verifies existing snapshot files by length and GDC MD5, then fetches missing primary TSVs with three concurrent requests at most. The initial acquisition reused eight matching open source files before the P0 amendment. All eight subsequently matched fresh GDC retrievals by length, MD5 and SHA-256. Original copies remain in place. Their receipts date verification in this snapshot. The initial pilot receipt predates the origin field and was downloaded directly from GDC. The current CLI has no historical or smoke cache search.

An independent second acquisition using pages of 200 reproduced the complete ordered clinical and STAR metadata and dictionary checksums. The [provenance policy](../../experiments/brca/provenance.json) pins the source and [handoff](../../experiments/brca/handoff.md) defines the encoding. A fresh query must match this reviewed reference regardless of snapshot name. A changed release or source requires a separately reviewed reference before use.

The final audit.json includes the snapshot and software digests, schema, original file receipts, private specimen and exclusion decisions, label and site counts, and precision inputs. Every selected link carries its assay and receipt hashes. Aggregate counts are printed only after checks. **Replay makes no network requests** and checks the original pages, dictionaries, all file bytes, gene order, selected links and audit evidence against the saved report. Use the original audit revision for replay. No training or partitions are created.

On an interrupted acquisition, use the same name and command. Completed pages and verified TSVs are reused. An interrupted file restarts from its beginning. A failed batch can leave a private failure ledger. If a saved file fails verification, a receipt is missing for archived metadata, the query changes, or release consistency fails, retain the original evidence and use a fresh snapshot after investigation. Do not repair records in place or substitute smoke inputs. Distinct releases require a fresh audit and policy review.

## Resource planning before full acquisition

The metadata listed 5.22 GB across all STAR files and 4.71 GB for primary-linked files. The machine had more than 640 GB free at preflight. Allow at least 6 GB for this single snapshot plus independent backup capacity. A 4.25 MB pilot took about 3 seconds, suggesting roughly 55 minutes serial or 18 minutes idealized across three requests before service overhead and retries. These are estimates. The private receipts are the timing record.

Stream checks one file at a time after download. The pilot axis implies 186 MiB for a dense 401 × 60,660 float64 matrix, excluding framework overhead and fold copies. Budget at least 2 GiB for the audit and measure the separate model runner before fitting. A 305-file validation sample took about 18 seconds, suggesting roughly 65 seconds for all primary TSVs on this host before checksum and disk overhead. No training-speed claim is made.

Observed acquisition spanned 06:38–07:14 UTC, about 36 minutes including retries. The initial batch logged 31 files requiring recovery. Reuse and targeted retries retained successful bytes. The final snapshot contains 1,111 primary TSVs totaling 4,713,913,640 bytes. Preserve the original failure ledger alongside final validation.
