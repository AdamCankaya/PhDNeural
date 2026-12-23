# Agent A source verification and retrospective projection

**Review draft 1.0.0 · 21 December 2026 · H1, H4, M1, M2**
Two separate environments are required. Only reviewed code crosses the boundary. [Endpoint](endpoint.schema.json), [provenance](provenance.json) and their pinned bytes remain v1.0.0. These checks add no permission and leave B's dated loader unchanged. See [coordination](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7904788830).

## STAR receipt verification patch 1.0.1 (23 December 2026 UTC)

[Sentinel's independent probe](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7946505603) identified eight accepted invalid origins at abb0900. This correction tightens acquisition validation. The serialized receipt, private parent, endpoint, provenance policy, projection and B/C interfaces retain their existing fields and versions.

1. The audit checks the pinned GDC release and listing before calling the [STAR adapter](../../src/data/adapters/brca/assay.py). The adapter reconstructs the expected GDC origin, URL, file identity, version, release, workflow, size, MD5 and status from fixed source policy and that listing. The API base is fixed by the adapter. A caller-supplied row or a string saying GDC cannot establish authenticity.
2. For a cached file, offline and restart paths check the canonical receipt bytes, exact field set, UTC timestamp format and SHA-256 syntax before reading measurements. They then check the bytes and recheck receipt stability. Reject absent, empty, synthetic or unknown origins without fetching or rewriting. A timestamp's format does not prove the event occurred. Full source and parent reconciliation remain required.
3. Only a fresh, verified retrieval can generate a receipt. An orphaned TSV or receipt requires investigation. Preserve the incomplete generation and use a separately authorized new snapshot if necessary. Never generate a new origin for cached bytes.
4. The recorded software hash for assay.py changes. Full replay of a pre-patch audit under the corrected software must fail the strict evidence comparison. Retain historical bytes and decisions. A prior successful replay does not close the new finding. Before protected use, the custodian and independent reviewer must authorize and document a separately versioned verification against the preserved original, reconciling every change and parent under the corrected code. No automatic migration, historical validator fallback or protected replay is authorized.

Reproduce on fabricated inputs only with the [offline test](../../tests/test_brca_research_audit.py) named `test_receipt_origin_is_strictly_bound_before_use_or_rewrite`. Require both positive controls and four origin refusals per path. The GDC value here is a simulated source designation. **SYNTHETIC · DEVELOPMENT ONLY · INELIGIBLE FOR SCIENTIFIC EVIDENCE** applies throughout. No source designation or check grants authorization.

## Private audit parent 1.0.0 · A to B and Integration

In the isolated acquisition environment use [verify_audit_parent](../../scripts/verify_brca_source.py) with the private snapshot name and the complete candidate lineage object. Use the repository scripts directory on the Python import path. The candidate is the exact `evidence.lineage` from the archived audit, including all records in their original order. No subset, path shortcut, renamed fields or additional keys. A reviewed code checkout and protected read-only snapshot throughout verification are prerequisites.

1. Require the pinned policy, exact audit-only scope, canonical archived JSON and every candidate field. Replay the entire original audit offline. This checks open project membership, independent source pins, dictionaries, pages, assays, gene order, selected relationships and pathology-derived outcomes. Verify unchanged archive bytes at return. Missing evidence, mismatch or exception stops the consumer. Success returns `None`. Never persist success as a permit.
2. A single verified participant binds case, sample, aliquot, file and index diagnosis keys. Record checksums cover the case, diagnosis, file metadata, GDC MD5, expression SHA-256, receipt and endpoint. Verify the complete record and parent list against replay. The source policy requires zero synthetic rows, no fallback and no split. An audit parent cannot authenticate a different matrix. B must independently reproduce each selected file's ordered gene column and the pathology mapping before using any derivative. Block mismatches before projection.
3. Use the full shared endpoint SHA-256 computed from validated JSON via [the specified encoding](handoff.md#cross-track-compatibility-checks). Every derivative must bind its exact parent content, row order, transformation, label provenance and purpose. Recompute on load and before every reuse. C's compact policy digest stays local.
4. Reject caller-supplied approvals, including plausible strings or identical copies of authorization metadata. This interface has no grant operation. B must disable research reservation. Integration must verify independent authorization tied to the precise run, snapshot, versions, checksums, endpoint, policy and split, and enforce both storage directions. Content consistency cannot establish operator identity or host isolation. No current research invocation is eligible.

## Independent fixture parent 1.0.0 · development only

**SYNTHETIC · DEVELOPMENT ONLY · INELIGIBLE FOR SCIENTIFIC EVIDENCE**

In an isolated environment without any research roots, reproduce the following with the two [hand-authored examples](synthetic.json), the pinned fixture declaration and the [source helper](../../src/data/adapters/brca/fixture_parent.py). No live records are used to create examples. The helper calls the existing `verify_fixture` before projection. Existing consumers can retain that verifier and must preserve equivalent evidence.

```python
import json
from data.adapters.brca.endpoint import EXPERIMENT
from data.adapters.brca.fixture_parent import fixture_parent, verify_fixture_parent
from data.adapters.brca.provenance import POLICY

example = json.loads((EXPERIMENT / "synthetic.json").read_bytes())
declaration = POLICY["fixture_policy"]
parent = fixture_parent(example, declaration)
checked = verify_fixture_parent(example, declaration, parent)
print(checked["warning"])
```

The closed parent object copies all fixture declaration fields, adds schema `brca-fixture-parent/1.0.0`, three false flags (`research_split`, `research_training`, `scientific_release`), ordered parent identifiers [fixture snapshot, endpoint digest, policy digest] and an ordered records array. For each row hash the complete row, [feature names, TPM values] and [edition, raw N, label] separately as `record_sha256`, `measurement_sha256` and `label_sha256`. Apply the shared encoding to each. Reproduce and compare the full object. Preserve the original warning visibly and in metadata through every output. The parent covers only this exact pair of examples. Other fabricated generators need independently pinned generation evidence. Repetition or resampling of these rows cannot establish fold support.

[Regression examples](../../tests/test_brca_research_audit.py) include a changed measurement, a relabeled row, missing fields, a changed record digest, swapped parents, warning removal, promotion, an invented approval, and a fabricated matching candidate and archive that fail source replay. B and C must reject altered downstream data even when accompanied by the correct original parent.

## M1 · Proposed retrospective projection 1.0.0

Question and review boundaries are in the [scientific review](A2_SCIENTIFIC_REVIEW.md). This is a private projection specification for B. No real projection is authorized. The dated API continues to require observed collection, availability and index dates in order. Route this endpoint separately and reject it in any prospective path. Do not convert to dated rows.

| Private input or derived field | Type and source | Rule |
|---|---|---|
| Keys | Canonical UUID strings from the verified lineage, full participant barcode from the case | Exactly one selected file, sample, aliquot and index diagnosis per person. Match within case and confirm the one-to-one person mapping. |
| `assessment` | Fixed enum `archived_expression_readout` | Logical point only. No timestamp or fabricated availability field. |
| `procurement_days` | Integer or null from selected sample `days_to_sample_procurement` | Procedure yielding tissue. Keep unknown as null. |
| `receipt_days` | Integer or null from selected sample `days_to_collection` | Processing center receipt. Never substitute for procurement, processing completion, assay availability or surgery. |
| `treatment_start_days` | Ordered list of integer or null offsets from index diagnosis treatments | Retain missing values. Empty list means no event rows available. Neither establishes untreated status. |
| `timing_flags` | Three booleans in order | Procurement missing, receipt missing, no dated treatment start. Recompute from verified parents. |
| `label` | Exact ordered class string from the index diagnosis | Require the [v1 mapping](endpoint.schema.json), original code and edition to agree. |
| Assay | Verified ordered float64 TPM vector | Only the allowed gene column. Never project flags, dates, identifiers or label evidence into X. |

Use diagnosis-relative days and day-zero index disease. Recompute the original [selection and flow](../../src/data/adapters/brca/feasibility.py) before projection. Never reselect a specimen after a failure. Reject non-integer offsets including booleans, negative receipt, procurement or treatment starts, known receipt earlier than procurement and treatment before known procurement. Equality has day resolution only. Require `prior_treatment` exactly `No`. Unknown timing can remain solely under the reviewed retrospective policy. Quarantine inconsistent cases at A eligibility and stop the B import on any difference from A's decisions. No substitution, imputation or additional silent exclusion.

Fabricated timing examples below assume every other criterion is met. A pass means this timing check alone passes.

| Procurement | Receipt | Treatment starts | Expected |
|---|---|---|---|
| null | 90 | [] | Pass with unknown procedure and treatment dates |
| 5 | null | [5, null] | Pass with unknown receipt and uncertain same-day sequence |
| null | null | [null] | Pass with all three flags, subject to review |
| 6 | 5 | [] | Reject reversed sequence |
| 6 | 9 | [3] | Reject pre-procedure treatment |
| null | 9 | [-1] | Reject pre-index treatment |
| false | 9 | [] | Reject wrong type |

B must demonstrate identity and timing replay, date substitution rejection and separation from dated validation. C must verify the shared digest and derivative parents independently. Integration owns joint hostile tests, environment separation and approval enforcement. M1 remains pending pathology and investigator acceptance and downstream implementation.
