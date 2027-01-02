# A1 R8 upstream acceptance matrix

2 January 2027 · Atlas 01 · Documentation and synthetic checks only · **Formal acceptance blocked**

Reviewed base [9b4a277f4d88dfeb6a1cffb33008c6ac70ace300](https://github.com/AdamCankaya/PhDNeural/tree/9b4a277f4d88dfeb6a1cffb33008c6ac70ace300) against [Sage's four criteria](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8311751266) and [Sentinel's packet](../../verification/A1_REVIEW_PACKET.md). This expands the [original handoff](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8311764151). No original material was opened. The inventory classifies claims in approved documentation. A missing attestation means unknown here, without implying loss.

## 1. Evidence inventory

| Item | Classification | Evidence and limit |
|---|---|---|
| Independently authenticated contemporaneous originals | Confirmed acquisition-time evidence | **None established within this scope.** Git establishes which code and documents are recorded. A receipt format, dated narrative or stored digest alone cannot establish independent custody at acquisition. |
| Release and access | Owner-reported acquisition-time evidence | [Register](brca_access_register.md) reports open GDC TCGA-BRCA release 46.0 (10 August 2026), acquired 21 December 2026, 06:38–07:14 UTC. Require the original status response, service revision, timing, release continuity and access evidence. |
| Queries and fields | Owner-reported acquisition-time evidence | [Query definitions](../../src/data/adapters/brca/snapshot.py) specify JSON, offset and size, projected CASE_FIELDS and FILE_FIELDS. Cases use project.project_id in TCGA-BRCA, case_id ascending. Files use cases.project.project_id in TCGA-BRCA, open access, Gene Expression Quantification and STAR - Counts, file_id ascending. Project summary uses open scope and size zero with data_category, data_type and access facets. Compare exact historical requests, warnings and responses, including the version/data_release warning exception. |
| Dictionaries and pages | Owner-reported acquisition-time evidence | Case, diagnosis and sample dictionary JSON and SHA-256 receipts. Five pages per main listing at size 250. [A1 report](brca_A1_acceptance.md) also reports agreement at size 200. Compare all offsets, totals, distinct keys, fields, sort order, warning sets and facet digests. An alternate page size is a cross-check only. |
| Assay bytes, source checksums and receipts | Owner-reported acquisition-time evidence | [Inventory](brca_inventory.md) reports 1,231 listed STAR files and 1,111 primary-linked files. Require per-file origin, URL, release span, file version, workflow/version, timestamp, status, size, GDC MD5, local SHA-256, ordered GENCODE v36 feature axis and finite nonnegative unstranded TPM. Verify against independently anchored originals. |
| Failure and recovery history | Owner-reported acquisition-time evidence | The register distinguishes the initial socket denial from the later batch with 31 files requiring recovery. Targeted retries reportedly retained verified files. Require the initial ledger and a per-attempt reconciliation to final receipts. Successful final totals do not prove recovery history. |
| Original executable, dependencies and runtime | Unknown or unavailable | [8ddfa14c13429e8a427c0426191aa8006dae449b](https://github.com/AdamCankaya/PhDNeural/commit/8ddfa14c13429e8a427c0426191aa8006dae449b) is an implementation reference. The exact acquisition working tree, interpreter, package versions, configuration and execution record cannot be certified from that commit or today's requirements. |
| Original selection and policy bytes | Custodian confirmation required | [Endpoint 1.0.0](../../experiments/brca/endpoint.schema.json) and [policy 1.0.0](../../experiments/brca/provenance.json) describe the reviewed rule and source pins. Establish which exact versions governed collection, selection and replay separately, including any differences. |
| Same-environment replay | Later verification evidence | [Owner account](https://github.com/AdamCankaya/PhDNeural/blob/4667443d8d8e2c317652cff0ddcc38a5f3e4bee2/BASIL/docs/data/brca_inventory.md) cites b2cdd183ca4ca4607d8ca20dc25ec53674dbac10 on 21 December. Its audit script, assay, feasibility and provenance code differ from 8ddfa14. Same-day replay is still later evidence. |
| Corrected receipt origin | Later verification evidence | [9aa79615fac5a21e0a1edcc88379a4e1fab69ccf](https://github.com/AdamCankaya/PhDNeural/commit/9aa79615fac5a21e0a1edcc88379a4e1fab69ccf) introduced [binding 1.0.1](../../experiments/brca/SOURCE_BINDING.md) on 22 December. The assay program hash changed. Strict comparison with pre-patch evidence must fail. Preserve both records. Never rewrite, downgrade or issue replacement receipts. |
| Restart, corruption, origin and restoration checks | Synthetic verification evidence | [Tests](../../tests/test_brca_research_audit.py) and [recovery procedure](brca_recovery.md) cover fabricated failures, independent copy and fresh restore checks. A detached digest tests copy fidelity, without authenticating acquisition. |
| External pins, immutable backup and actual restoration | Custodian confirmation required | No independently dated acquisition anchor, immutable encrypted generation, separate restore attestation, unchanged-consumer result or before/after digest comparison established here. A later witnessed baseline must retain its own date and scope. |

## 2. Selection and handoff

See [field-level reconciliation](brca_R8_lineage.md) and [first-decision specification](../../experiments/brca/A2_FLOW.md). The independent reviewer must reconstruct before comparing with owner decisions. Do not compare only class counts.

| Control | Permitted evidence and engineering gap | Independent acceptance requirement |
|---|---|---|
| 1. Source scope | Pinned projection and checks exist. The inventory cannot prove when the external pins were held. | Establish origin and complete receipt chain before interpreting downstream agreement. |
| 2. Relationships | Validate upstream cardinality before eligibility. A duplicate diagnosis ID is an inventory error. Distinct competing primary diagnoses cause a clinical exclusion. | Check each relationship including competing primaries, repeats and timing. Clinical review must resolve ambiguous malignancy linkage. Never count corrupt ancestry as an exclusion. |
| 2. Selection | Primary tumor with OCT or explicit Unknown preservation. Choose the lowest sample, aliquot, file UUID tuple once per case before labels. [Existing tests](../../tests/test_brca_research_audit.py) cover failure after selection. | Shuffle valid inputs and mask labels at selection. Compare selected identities by case, keeping the authenticated source serialization unchanged. Never rescue a failure with another assay or infer chronology from UUID order. |
| 3. Decisions | [Additional synthetic tests](../../tests/test_brca_r8_selection.py) address selection invariance and competing reasons. The production flow emits a single first decision. It does not supply an independent second-order reconstruction. | Reconcile all 1,098 historical decisions, distinct from the 1,111 primary files. Keep an explicit unknown state and record overlapping reasons separately. Compare exact eligible identities, selected links, labels and class totals. |
| 4. Historical integrity | Only a synthetic recovery rehearsal is established here. | Independent verifier checks custody, immutable backup, fresh isolated restore, unchanged consumer and matching external digests before and after. Separate any authorized corrected verification by version and explicit original parent. |

Owner order is specimen, index, prior treatment, timing, edition, N. Independent sensitivity order is index, prior treatment, edition, N, selected specimen, joint timing. Apply only evaluable checks. Explain every first-reason movement privately. Historical 1,098 − 25 − 672 = 401 and 192 + 209 = 401 are reconciliation expectations only. The separate clinical-first 410 is an intermediate screen. Neither arithmetic nor a fabricated example demonstrates roster equality.

### Synthetic checks added for [Sentinel’s request](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8312057774)

Run `.venv\Scripts\python.exe -m pytest -q --tb=short --maxfail=3 BASIL/tests/test_brca_r8_selection.py` from the repository root.

| Test in test_brca_r8_selection.py | Evidence boundary |
|---|---|
| test_complete_candidate_ancestry_and_label_masking | Assert both candidates’ participant, case, diagnosis, sample, aliquot and file tuples. Independently vary reversal and removal of N, stage and edition. The same link must win. |
| test_inconsistent_unselected_candidate_stops_before_ranking | Corrupt the other candidate by duplicating sample or aliquot identity, changing the parent or removing its association. Each fails before ranking. |
| test_timing_failure_keeps_selected_link_even_with_eligible_alternative | Verify the alternative passes timing but the failed selection remains bound to its three assay identifiers. |
| test_first_exclusion_crosswalk_and_eligible_roster | Compare seven hand-scored first-reason pairs and two complete retained tuples with labels. Includes a first reason moving from timing to unknown N and a specimen failure masking competing primaries. The test reuses production predicates and cannot establish independent reconstruction. |
| test_inventory_rejects_diagnosis_id_reused_across_cases | Reusing a diagnosis identity across people must stop inventory before clinical screening. |

No production rule change was indicated. The previously missing combined regression checks are addressed on fabricated inputs. Ada owns the unique four-ID to six-ID parent match and rejection of ambiguous or substituted ancestry in B. Sentinel owns cross-revision integration. Atlas should reassess if a reviewer reports a concrete mismatch or the rules change.

## 3. Questions for the custodian and Sentinel

1. Who held the original external source, policy, program and receipt digests, where is the authenticated dated custody record, and which pins were added later?
2. Which exact code, environment, query and dependency records cover acquisition, selection, replay and each retry? Can the complete failure ledger be reconciled without replacing evidence?
3. Which protected backup generation, recovery keys, access logs and independent restore evidence exist? Was the expected digest retained separately from the copy under examination?
4. Who can document scope, competence, conflicts and independence from acquisition, selection, custody, prior verification and expected outputs? Route unresolved assignments through Clara and Adam. Use a qualified independent alternate where necessary.

**Stop** for missing authority, unestablished origin, unexplained drift, contradictory ancestry, mismatched restoration or unresolved selection differences. Isolate affected evidence and preserve all versions. A later baseline cannot repair missing historical provenance. Sentinel should obtain only a cleared, signed and dated disposition with revisions, checks, exceptions and owners. Keep identities, logs and crosswalks private. No protected inspection, replay, partitioning, training, freeze or release follows from this document.
