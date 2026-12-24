# BRCA scientific review intake and completeness procedure

[Live assignment status and evidence](../BRCA_REVIEW_TRACKER.md) · Never infer receipt from a prepared request.

Owner: Agent 04 — Sentinel (coordination, preservation, and completeness only)
Review cycle: BRCA-REV-008 (evidence preservation) and BRCA-REV-012 (completeness verification)

## Purpose and boundary

This procedure preserves submitted review material and checks that the planned BRCA multidisciplinary package is traceable and complete. It does not author a finding for another agent, adjudicate scientific disagreement, accept a decision, or authorize research. Reviewers keep their own voice and conclusions. P0 restrictions and the separate research-authorization gate continue to apply.

Use the [knowledge-gap index](../KNOWLEDGE_GAPS.md) for existing decision links. The required [BRCA review source manifest](../evidence/BRCA_REVIEW_SOURCE_MANIFEST.md) is the package's provenance anchor: record its exact revision and verify it exists before declaring the source package assembled. Do not infer a manifest's contents from this link.

## Intake record for each submission

Create an intake entry in the authorized assignment/evidence record (not a competing tracker here) with:

- Assignment ID and assigned permanent owner; source package revision / manifest reference.
- Deliverable title, authoring role, submitted-at UTC, and actual channel or repository evidence URL.
- Exact source revision reviewed, retrieval dates and reference identifiers where applicable.
- Receipt state and completeness-check state as separate fields.
- Dependencies, missing appendices or source limitations; next action and responsible owner.
- Integrity note: retain the submitted original unchanged; any normalization or factual discrepancy is a separately authored, linked record with its own provenance.

Use distinct lifecycle evidence: `ASSIGNMENT PREPARED` is not `DELIVERED`; delivery is not acknowledgement; acknowledgement is not submission; submission is not verification or scientific approval. No status advances from silence, a notification, a draft, or another agent's report. Do not publish confidential or restricted material in a public channel.

## Fourteen-item consolidation-input checklist

Mark each `PENDING`, `RECEIVED`, `CHECKED`, or `BLOCKED`, with a link and responsible owner. “Checked” means traceability/completeness was checked, not that the content was endorsed.

1. Iris's original Biological Decision Memo, preserved without rewriting.
2. Atlas's factual BRCA provenance briefing.
3. Ada's factual assay and preprocessing briefing.
4. Max's factual computational-methodology briefing.
5. Sage's independent statistical review.
6. Athena's independent scientific evidence review.
7. Clara's independent governance and human-decision review.
8. Sentinel's Iris configuration and integration verification evidence.
9. Versioned source manifest at `../evidence/BRCA_REVIEW_SOURCE_MANIFEST.md`.
10. Cross-linked inventory of outstanding scientific decisions using existing IDs (see [DECISIONS.md](../DECISIONS.md)); no duplicate decision register.
11. Preliminary agreement / conditional agreement / disagreement record preserving each reviewer attribution.
12. Unresolved specialist consultation requirements, with actual decision authority distinguished (see [ADVISOR_QUESTIONS.md](../ADVISOR_QUESTIONS.md)).
13. Current research-gate status, including all five P0 conditions and the separate authorization state (see [BD-08](../DECISIONS.md)).
14. Completeness report listing missing evidence, source limitations, blockers, and exact next actions.

## Receipt, source integrity, discrepancies, and dissent

- Freeze the common package by exact commit/revision and manifest before the independent review wave. Give Sage, Athena, and Clara the same underlying inputs. Do not circulate one reviewer's new conclusions to another before independent submissions are received, unless a documented process requires it and the independence limitation is recorded.
- Preserve originals, links, authorship, timestamps, citations, and source hashes/revisions when available. Never silently edit a memo to “correct” it. If verification finds a factual mismatch, preserve the original statement and create a separately attributed discrepancy note describing the source, exact mismatch, verifier, date, and unresolved/ resolved state.
- A citation's presence is not evidence verification. Record whether a source was directly retrieved, abstract-only, indirect, inaccessible, corrected/retracted, or otherwise limited. Do not invent references or missing review content.
- Record agreement, conditional agreement, disagreement, and insufficient evidence by reviewer and claim/decision ID. Do not force consensus or resolve a material scientific dispute in this intake procedure. Preserve minority views and route the required question to the qualified human authority.
- If a reviewer is unavailable, keep that item pending or blocked, state the actual communication evidence and next action, and continue independent permitted work. Do not impersonate, infer acknowledgement, manufacture a report, or treat inactivity as release of custody.

## BRCA-REV-008 and BRCA-REV-012 closure criteria

**BRCA-REV-008 — preserve findings:** complete only when each actually submitted source item is preserved unchanged, attributable, linked to the pinned manifest/revision where applicable, and its limitations/discrepancies are separately traceable. Missing deliverables stay pending; this ID does not mean the full package exists.

**BRCA-REV-012 — completeness verification:** complete only after the fourteen items above have evidence-backed states, all relevant links/revisions are checked, missing items and disagreements are explicit, and the final completeness report records the next action for each blocker. Completeness is not endorsement, formal milestone acceptance, scientific approval, institutional approval, or research authorization.

## Research boundary

This intake can support review of public/authorized documentation only. It does not authorize protected-data access, replay, patient partitioning, holdout reservation, model training/evaluation, or publication. Keep `BD-08` blocked until each applicable technical, scientific, institutional, investigator, and release requirement is independently met and documented.
