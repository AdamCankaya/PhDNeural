# R13 identifier boundary for upstream source and B1 rows

**Status:** Synthetic interface clarification. This document does not authorize research access, cohort creation, specimen selection, or model training. It does not change either interface.

## Verified field scope

At source revision `9b4a277f4d88dfeb6a1cffb33008c6ac70ace300`, B1 `Observation` in `BASIL/src/data/adapters/brca/research_loader.py` has identity fields `case_id`, `participant_id`, `specimen_id`, and `aliquot_id`, followed by `label` and ordered `values`. The normalized clinical rows carry `case_id`, `participant_id`, `is_synthetic`, `index_time`, and `labels`. Normalized assay rows carry `case_id`, `participant_id`, `is_synthetic`, `specimen_id`, `aliquot_id`, `collected`, `available`, `descriptors`, and `features`. Time values are interpreted using the policy time unit. The loader rejects duplicate specimen or aliquot identifiers and inconsistent case/person mappings.

The proposed R13 upstream source binds six identifiers: `participant_id`, `case_id`, `diagnosis_id`, `specimen_id`, `aliquot_id`, and `file_id`. This supports synthetic source ancestry and substitution checks. It does not expand B1's normalized observation. R13 contains no timestamps and therefore cannot establish collection, processing, receipt, treatment, diagnosis, or prediction chronology.

A2's separate `ArchivedProjection` in `BASIL/src/data/adapters/brca/retrospective.py` carries `case_id`, `diagnosis_id`, `sample_id`, `aliquot_id`, and `file_id`. Its `sample_id` is a projection field for a specimen. It is not an alias silently accepted by B1. The archived projection is not a B1 observation or an input to B2 or C.

| Identifier | R13 source | B1 observation | A2 archived projection | Meaning and boundary |
|---|---:|---:|---:|---|
| `participant_id` | Yes | Yes | No | Participant grouping key. B1 checks its mapping to `case_id`. |
| `case_id` | Yes | Yes | Yes | Case-level join key. |
| `diagnosis_id` | Yes | No | Yes | Bound upstream for ancestry and retained in the A2 projection. Never append to B1 rows. |
| `specimen_id` | Yes | Yes | No | B1 specimen identity. |
| `sample_id` | No | No | Yes | A2 projection name for the specimen. No implicit field alias. |
| `aliquot_id` | Yes | Yes | Yes | Assayed material identity. |
| `file_id` | Yes | No | Yes | Source-file ancestry and A2 projection field. Never append to B1 rows. |

## Synthetic contract boundary

The source owner must bind all six IDs to each fabricated source record and its verified parent. Missing, duplicate, contradictory, or mismatched identifiers must fail closed. Records must have deterministic order before hashing and parent construction. IDs must not be borrowed across records or scenarios, and labels or measurements must not be derived from identifiers. This contract is synthetic lineage evidence only. It cannot authenticate GDC acquisition, establish clinical eligibility, or validate specimen timing.

B1's normalized row remains limited to its four existing identity fields plus label and feature values. `diagnosis_id` and `file_id` remain upstream lineage fields unless Ada proposes a versioned B1 interface change and Sentinel reviews it. The source's lack of time fields cannot satisfy B1's time validation or support temporal claims. Do not fill or infer time values from an ID, receipt, scenario, or other field.

## Ownership and escalation

Atlas (01) owns the endpoint and upstream identity definition. Ada (02) owns B1 normalization and B2 grouping. Max (03) owns downstream model interfaces. Sentinel (04) owns integration verification. Sage (05) independently reviews scientific implications.

Coordinate through the authorized #520 protocol, including R13 request comment `8202651079`, and the #597 verification thread. Escalate a changed endpoint or parent pin, a field or cardinality mismatch, one participant mapping to multiple cases, any inability to bind all six IDs, a proposal to place `diagnosis_id` or `file_id` in B1 rows, or chronology claims without timestamps. Stop affected verification until owners and Sentinel reconcile the contract. Clinical interpretation remains for qualified human review.
