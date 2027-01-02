# A1 acceptance report · TCGA-BRCA

> **2 January 2027 - A1 formal acceptance ON HOLD.** Adam deferred sign-off pending qualified independent human review. Engineering evidence stands. Continue A2 preparation and synthetic checks only. No protected replay, endpoint freeze or research authorization. The [current decision and restart criteria](../../verification/READINESS.md) supersede earlier scheduling and status notes below.

**23 December 2026 · A1 target 8 January 2027 · Engineering evidence submitted for review · Institutional use and independent acceptance pending**

For [A1 and R1](../plans/RESEARCH_PREVIEW_2027-04-30.md) and [#492](https://github.com/AdamCankaya/PhDNeural/issues/492). [P0](https://github.com/AdamCankaya/PhDNeural/issues/520) remains open. The authorized task was acquisition and feasibility verification. Training, research partitioning and release remain disabled.

[Register and replay instructions](brca_access_register.md) · [Inventory and exclusions](brca_inventory.md) · [Dictionary](brca_dictionary.md) · [Disclosure checklist](brca_institutional_review.md) · [Technical handoff](../../experiments/brca/SOURCE_BINDING.md)

## Evidence and responsibility

The [acquisition CLI](../../scripts/audit_brca_preview.py) orchestrates the [A1 modules](../../src/data/adapters/brca/). Named checks below are in the [offline suite](../../tests/test_brca_research_audit.py) with independently fabricated inputs. Observations are from the private live acquisition and same-environment replay. No CI test uses a participant record.

| Requirement | Implementation | Verification evidence | Outstanding dependency and owner |
|---|---|---|---|
| Dataset and version identity | snapshot.py and provenance.py pin GDC TCGA-BRCA release 46.0 (10 August 2026), source projection, dictionary set and facets | Two searches at page sizes 250 and 200 agreed. Full snapshot ID in [source policy](../../experiments/brca/provenance.json). Changed dictionary and origin tests reject mismatch. | A complete for this release. Integration independently replay before acceptance. |
| Open-only access and acquisition scope | Public case search, open project facets and open released RNA-Seq STAR - Counts TSV checks before download | 27,931 open project files including 2,288 clinical-category files listed. 1,231 STAR records. No token or controlled retrieval. Unverified assay and totals tests. | A verified technical access. Investigator and institution confirm use beyond this audit. |
| Page completeness and distinct people | Fixed ordering, total reconciliation, unique UUID and full barcode cross-check, no changes across pages | Five pages per 250-size query. 1,098 unique cases and participants, 1,342 diagnoses in 1,097 people. Bad pagination, schema and cardinality tests. | A complete. Repeat on release change. |
| Restart and immutable preservation | snapshot.archive creates once. Verify URL, original receipts and bytes on resume. Fail on incomplete offline evidence. | Interrupted metadata recovery and download restart tests include absent and corrupted files. All primary files ultimately verified. | A complete. Storage owner must verify backup, access separation and restore. |
| Actual assay integrity and capacity | assay.py checks size bounds, GDC MD5, local SHA-256, GENCODE v36 and finite nonnegative TPM in exact order | 1,111 primary TSVs, 4,713,913,640 bytes and 60,660 genes per file. Corruption, oversized response and gene-field tests. Resource estimates in register. | A complete. B verify the projection and Integration verify isolated runtime. No methylation fallback indicated. |
| Biospecimen and index diagnosis linkage | Within-case file entity to aliquot to sample, exact barcodes, canonical specimen ordering before labels, one qualifying primary diagnosis | 1,106 primary samples across 1,095 people, 11 with repeat observations. 1,096 index diagnoses and 1,093 people with a primary assay and index. Deterministic selection and receipt tests. | A complete. B must reproduce the exact selection without date substitution. |
| Eligibility and clinical lineage | feasibility.flow records first failure. Require original 7th-edition pathology and verified source parents. No fallback. | 1,098 less 25 assay, diagnosis, therapy or timing exclusions and 672 edition or N exclusions gives 401 (192/209). Private decision-level reasons retained. Flow, forged-label and time tests. | A engineering complete under provisional rules. Pathology and investigator review pending. |
| Snapshot reproducibility and H1 | Private schema brca-a1-a2/1 includes query metadata, program digests, downloads, cohort and lineage. [Parent check](../../scripts/verify_brca_source.py) requires full offline replay. | All 1,098 decisions and 401 links replayed locally. Fabricated matching archive and caller, altered checksums and invented approval fail. | A local checks complete. B enforce on consumption. Integration and independent reviewer verify protected source and authorization. |
| H4, privacy and disclosure | [Fixture verifier](../../src/data/adapters/brca/fixture_parent.py) binds independent rows and warnings. The CLI restricts printed keys and suppresses small counts and linked totals. Research storage is Git-ignored. | Negative tests cover altered measurements, parent loss, promotion and unsafe summaries. [Integration checked the original fixture](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7904715106). | B and C must propagate and recheck lineage. Integration must verify ACLs, isolation and export rejection. Disclosure reviewer must assess differencing. |

## Recovery and independent verification

The [original review revision](https://github.com/AdamCankaya/PhDNeural/commit/9cce3e6dd25daee856235e51484beb0041553807) merged through [#519](https://github.com/AdamCankaya/PhDNeural/pull/519). All real-data counts above are historical acquisition evidence. This follow-up used fabricated inputs exclusively. The [independent comparison](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7945850198) tied the earlier A revision to B 4472be7 and C 4ceba33 at 9fd2040, with the same Git tree as [#553](https://github.com/AdamCankaya/PhDNeural/pull/553). It does not cover this follow-up.

| Evidence | Verified engineering scope | Still required |
|---|---|---|
| [General inventory](../../src/data/adapters/brca/inventory.py) and [tests](../../tests/test_brca_inventory.py) | Validate page offset/count and total, open records and relationships on receipt and restart, conflicting case identities, unsafe components, duplicate files and checksums. | Atlas maintains this auxiliary inventory. Its counts and self-checksummed checkpoint cannot establish the release, identity or eligibility of the research cohort. The pinned audit uses snapshot.py and assay.py. |
| [Recovery rehearsal and independent procedure](brca_recovery.md) | A synthetic original, separate copy and fresh restore matched a detached tree digest. Offline replay rederived the parent. Changed, missing and additional files failed the copy check. | Custodian to establish independently protected original evidence, backup, encryption, ACL and retention controls. Sentinel to repeat synthetic checks at the submitted SHA and arrange a separately authorized restoration and replay. |
| [Clinical and statistical review](../../experiments/brca/A2_SCIENTIFIC_REVIEW.md) | Recorded eligibility and label lineage remain provisional. The endpoint and downstream inputs are unchanged. The corrected assay software requires a new independent verification record. | Investigator and Clara coordinate the human decisions. Protected case-to-specimen reconciliation and technical confounding checks remain open. |

The five [P0 conditions](https://github.com/AdamCankaya/PhDNeural/issues/520) remain open. Require lifecycle isolation, verified lineage at each boundary, zero contamination, mandatory denial tests and independent authorization and release controls. A match here confers no right to access data, form a partition, train or export.

## Other Spring sources · metadata only

Reviewed on 21 December 2026 under the [inventory](cohort_inventory.md). Counts below are GEO sample entries, potentially repeated and unrelated to BRCA. The public GEO series text queries used `targ=self&form=text&view=brief` and counted `!Series_sample_id` entries. No sample-level downloads or eligibility decisions for these studies.

| Source | Evidence and next action |
|---|---|
| Rheumatoid arthritis | [GSE42861](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE42861) lists 689 samples. A future cohort lead must reconcile individuals and phenotype completeness. |
| Alzheimer’s disease | [ADNI](https://adni.loni.usc.edu/data-samples/adni-data/) requires its agreement and publication conditions. Investigator to confirm current approval and visit matching. |
| Diabetes | [KORA F4/FF4](https://push-zb.helmholtz-munich.de/deliver.php?id=44804) requires a separate access request. [GSE184050](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE184050) lists 116 longitudinal expression samples. Investigator to check access, independent people and time origin. |
| Parkinson’s disease | [GSE111629](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE111629) lists 572 and [GSE145361](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE145361) lists 1,889 samples. Future lead to check overlap, platform and medication effects before any pooling. |

## Acceptance decision

**Blocked pending independent retest and authorized source review.** The earlier standalone checks missed a [High receipt-origin defect](https://github.com/AdamCankaya/PhDNeural/pull/556#issuecomment-7975421543). [Verification patch 1.0.1](../../experiments/brca/SOURCE_BINDING.md#star-receipt-verification-patch-101-23-december-2026-utc) requires rejection before reading cached assay bytes. The Atlas run of [Sentinel's unchanged probe](https://github.com/AdamCankaya/PhDNeural/blob/5c68cb93884562edbfec418246432da726cb24e1/BASIL/verification/receipt_origin.py) passed both valid controls and eight synthetic denials. Sentinel must rerun independently at the new SHA. Historical software evidence cannot be promoted to this revision.

Reproduce the original audit in an authorized, isolated environment using the register, compare all source and policy pins and document the private verification result. A revised release, evidence mismatch or policy change requires a separate reviewed snapshot or version. Preserve the original.
