# R8 identity and selection boundary

Atlas 01 · 2 January 2027 · [Acceptance matrix](brca_R8_acceptance.md) · Base 9b4a277f4d88dfeb6a1cffb33008c6ac70ace300

**No protected handoff has been established.** The B column describes fields accepted by Ada's strict dated [Observation](../../src/data/adapters/brca/research_loader.py), not evidence of a real transfer. No identifier is a predictor.

| Source identity | Upstream validation | B observation | Independent check |
|---|---|---|---|
| Case submitter barcode | [assay.link](../../src/data/adapters/brca/assay.py) checks full participant format and uniqueness separately from case UUID. The file's parent must agree. | participant_id | Reconcile the full case-to-person bijection. No barcode truncation or extra weight for repeats. |
| case_id | Valid, unique case UUID. Entity case and file parent must match the case containing the linked aliquot. | case_id | Check both directions, including cases without any selected sample. |
| diagnosis_id | Nested case relationship. [inventory](../../scripts/audit_brca_preview.py) checks global uniqueness. [index_diagnosis](../../src/data/adapters/brca/feasibility.py) validates the qualifying index UUID. | Absent | Reconcile every diagnosis and its case, including excluded and competing records. Uniqueness alone does not validate every non-index UUID or establish tumor correspondence. |
| sample_id | Unique sample UUID in case hierarchy. Primary tumor type, tissue, descriptor, full barcode pattern and allowed preservation determine eligibility. | specimen_id is the corresponding concept. No sample_id field. | Require an explicit identity crosswalk. Do not silently rename, infer correspondence from dates or equate a sample with an aliquot. |
| aliquot_id | Unique nested aliquot under sample, portion and analyte. Exactly one file association must resolve to that aliquot. Check associated barcode and hierarchy prefixes. | aliquot_id | Verify each file's association and compare all competing aliquots. One association per file does not imply one file per person. |
| file_id | Unique UUID and listing constraints. Eligible measurement evidence also binds bytes, origin and receipt. | Absent | Preserve the selected file, alternatives and independent receipt checks upstream. Never select by outcome or retry another candidate. |

## What crosses the interface

- The [eligible lineage](../../src/data/adapters/brca/provenance.py) carries case, diagnosis, sample, aliquot and file UUIDs. The participant barcode is bound through the case and its digest. It is not a sixth explicit identifier in that record. Verify against the original case. Reconcile excluded cases against the complete roster and first decisions, not only the eligible lineage.
- [Strict B1](brca_B1_upstream.md) accepts the four observation identities above plus label and ordered values. Normalized inputs have separate origin and synthetic flags, clinical index and label times, assay descriptors, collection and availability times. B's dated selection cannot certify Atlas's UUID-first selection. No clock may be manufactured from receipt or processing. Diagnosis, file and raw nodal components stay outside the strict row. Exclude all identity, timing, treatment, outcome components, follow-up, site and provenance fields from the feature matrix.
- The [archived projection](../../src/data/adapters/brca/retrospective.py) carries the five UUIDs, assessment, timing, label, ordered features and lineage. It is a distinct synthetic path outside B2/C. The [R13 companion](https://github.com/AdamCankaya/PhDNeural/pull/603) at 4786950c2c733be3a25a036c689baca8ae374e5f explicitly binds all six identities on fabricated rows only. Neither establishes original source linkage.

## Limits and owner actions

The direct nesting of a diagnosis in a case does not prove that a selected tumor is the index malignancy. Require qualified adjudication of bilateral disease, competing primaries, repeat comparability and treatment timing. A single flagged primary must meet the day-zero, diagnosis index, classification, breast site and invasive morphology checks. No second diagnosis can rescue a missing outcome.

Sentinel should coordinate Ada's confirmation that no unverified mapping or projection can enter the dated consumer. The independent reviewer must verify full ancestry and exclusion order on authorized originals. Sage reviews cleared exception dispositions. Clara coordinates the reviewer and authority record through Adam. Atlas has no authority to attest original custody, decide clinical exceptions or approve protected use.
