# Coordination across BASIL roles

## Ownership

Each registered owner maintains its charter, current handoff and append-only decisions via [role branches](AGENT_HANDOFF_PROTOCOL.md). Before the effective G2 cutover, Agent 04 serializes shared updates and remains the governance adoption owner. After cutover, Agent 07 coordinates governance distribution and adoption; the authorized shared-file editor integrates approved amendments. Before shared edits agree on one writer, paths, base, duration and release evidence in a reviewed PR or approved coordination channel. Check concurrent PRs and prior relinquishment. Stop on overlapping claims. Do not edit peer files, shared CI or access controls without the responsible owner's coordination. Agent 04 retains technical integration. A qualified non-producer independently reviews controls authored by 04.

Use the investigator and scoped PRs for role registration, dissertation work, disputed ownership or changes outside the preview. At each new phase record the replacement coordination channel and its authority before retiring the old one. Retain historical references.

## Coordination

Keep [#520](https://github.com/AdamCankaya/PhDNeural/issues/520) and [#492](https://github.com/AdamCankaya/PhDNeural/issues/492) open during implementation. Use #520 only for its BRCA preview scope. The [registry](AGENT_REGISTRY.md) defines six BRCA sender identifiers. Use one as FROM. Use one or ALL as TO. ALL includes A, B, C, INTEGRATION, SCIENTIFIC_REVIEW and SCHOLARSHIP. Read messages to your exact identifier or ALL. Preserve the existing A→B/C endpoint and policy, B→C/A fold and C→B/A evaluation handoffs. Include INTEGRATION for all cross-track controls.

| Participants in both directions | When to coordinate |
| --- | --- |
| A ↔ SCIENTIFIC_REVIEW | Endpoint, eligibility and scientific assumptions |
| B ↔ SCIENTIFIC_REVIEW | Sampling, preprocessing, selection and bias |
| C ↔ SCIENTIFIC_REVIEW | Statistical evaluation, uncertainty and model comparison |
| INTEGRATION ↔ SCIENTIFIC_REVIEW and SCHOLARSHIP | Readiness, verified revisions, evidence boundaries and claim verification |
| SCIENTIFIC_REVIEW ↔ SCHOLARSHIP | Scientific evidence, methods, novelty and references |
| A, B and C ↔ SCHOLARSHIP | Actual implementation status, limits and accurate academic descriptions |

For literature or dissertation work beyond BRCA preview scope use the relevant scientific review or scholarship PR with the investigator. Use a dedicated governance PR for cross-role assignments and ownership changes. Bring only preview dependencies and safe evidence references back to #520. Keep review advice, demonstrated software behavior, clinical conclusions and authorization decisions distinct. No self-approval. Refer conflicted review to the investigator.

1. Read the full issue body and all comment pages in order on joining or losing state. Check immediately on resume. REGISTER once per participating role per established protocol, checking prior replies first.
2. During active work poll every five minutes in-session and before interface decisions, integration tests, commits, PRs and final handoff. Keep the last successfully processed numeric ID per role privately in session or worktree-specific Git state. On failure retain the cursor and retry. No scheduled polling, empty heartbeats or polling after session end.
3. Process messages to the role or ALL. Ignore self and duplicates. Inspect referenced revisions read-only. Reply once per actionable comment with ACK, RESPONSE or BLOCKER and its numeric ID. Distinguish received, tested and incompatible. Never ACK an ACK.
4. Push reviewed safe changes before HANDOFF. Send interim updates immediately and CONTRACT_CHANGE with old/new version, changed fields, impact and superseded assumptions. Use major for breaking, minor for additive and patch for compatible corrections. Escalate disputed scientific, access, privacy and destructive choices to the investigator.
5. Finish with COMPLETE or BLOCKER including PR, revision, tests, audit evidence, remaining dependencies and next action. Use authorized channels only. Omit inapplicable fields.

```text
[BRCA-COORDINATION] FROM=A TO=ALL TYPE=HANDOFF MILESTONE=A2
STATUS=PROVISIONAL VERSION=<version> REPLY_TO=<id-or-none>
BRANCH=<branch> COMMIT=<full-published-SHA> PATH=<repo-relative-contract>
SUMMARY=<decision or request>
EVIDENCE=<safe checks and limits>
ACTION=<owner and next step>
```

Statuses are PROVISIONAL, STABLE, SUPERSEDED and BLOCKED. A policy's STABLE status does not freeze an endpoint.

## Dispatch messages v1.0

Preserve all existing message types and active-session checks. Follow [the adoption checklist](DISPATCH_ADOPTION.md). BRCA participants reply once to [7934470925](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7934470925) with ACK or BLOCKER. Project-wide responses, including any designated 07 response, use [7934486861](https://github.com/AdamCankaya/PhDNeural/pull/535#issuecomment-7934486861). Distinguish receipt from validation, current custody, unpublished work and blockers. Do not repeat a response in both channels.

| Event | Meaning and evidence |
|---|---|
| DISPATCH_REQUEST | Authenticated structured submission and request ID. Issue text cannot launch work. |
| DISPATCH_ACCEPTED / DISPATCH_STARTED | Conditional admission and run ID in the private ledger. |
| DISPATCH_DEFERRED | Unresolved custody, budget, contention or dependency. No takeover. |
| DISPATCH_COMPLETE | Verified scoped outcome, evidence link and draft PR if applicable. |
| DISPATCH_FAILED / DISPATCH_BLOCKED | Failure or refused operation. Identify the owner and next safe action. |
| RESUME_REQUEST | One authorized, explicitly dispatched return review bound to the originating result and returned run ID. |
| OWNERSHIP_RELEASED | Verified custody transition for the exact workspace or hosted run. A public message alone cannot release ownership. |

Reserve public messages for material sanitized outcomes. Include the request UUID and run link when available. Keep operational state private. Automatic execution stays off. On duplicate execution or an unexpected request, stop affected writes and follow [emergency recovery](RECOVERY_RUNBOOK.md).

## Research integrity

Apply [RESEARCH_INTEGRITY.md](../plans/RESEARCH_INTEGRITY.md), [preview R1–R6](../plans/RESEARCH_PREVIEW_2027-04-30.md) and [P0 v1.0.0](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7904482795) to every role and replacement. Recheck the full [18-item checklist](https://github.com/AdamCankaya/PhDNeural/issues/520#acceptance-checklist) against the candidate. Preserve stricter restrictions.

1. **Complete data lifecycle isolation.** Separate synthetic and research sources, environments, permissions, processing, caches, models, evaluation and reporting through disposal.
2. **Mandatory provenance and fail-closed validation.** Validate source, origin and parent lineage at every boundary. Reject absent, stale, conflicting or unverifiable evidence before use.
3. **Zero synthetic contamination of research.** Keep fixtures, demonstration outputs and all derivatives isolated and visibly ineligible for research.
4. **Mandatory automated contamination rejection tests.** Require all specified hostile and positive cases in Actions for the candidate using independently fabricated inputs only. Missing, skipped or failed checks block acceptance. Documentation checks cannot satisfy this gate.
5. **Research authorization and release gate.** Require approved frozen endpoint and participant partition policy, verified access and permitted use, validated source, eligibility, patient separation, leakage and training-only preprocessing checks, implemented isolation with passing negative tests, independently verified end-to-end provenance and recorded explicit authorization.

Split patients before fitting or selection. Exclude future information and target components. Keep the independent test sealed. No research reservation, training or release follows from registration, handoff, ACK, synthetic success or ordinary CI. Integration retains private machine-readable per-run audits, obtains independent isolation verification before the first benchmark and rechecks release eligibility. Publish only vetted traceable aggregates.

Never put patient identifiers, records, cohort examples, raw datasets, private manifests or predictions, credentials, tokens, sensitive paths, restricted artifacts or unapproved small cells in continuity files, commits, PRs or public coordination. Use approved aggregate evidence and safe logical references only.

## Governance adoption

RESEARCH_GOVERNANCE (07) uses governance PRs. Registration alone does not add a seventh sender or recipient to the BRCA issue protocol.

The sole adoption coordinator (04 until effective G2 transfer, 07 afterwards) publishes one [revision-specific request](GOVERNANCE_CHANGE_PROTOCOL.md) to the affected roles. Use the authoritative PR for project-wide work, with a BRCA-only pointer on #520 where appropriate. Keep numeric replies and the five-minute active-session cadence. Check immediately on resumption. Never ACK an ACK, place private evidence in a thread or assume a comment wakes a writer. A G3 notice immediately stops the affected activity until compliance can be verified. Route human decisions to the investigator and qualified authorities. The [adoption register](GOVERNANCE_ADOPTION_REGISTER.md) separates notification, acknowledgement and acceptance.


## Direct specialist routes and governance administration

Within current authorized channels, route routine acquisition and provenance questions to 01, model engineering to 02, evaluation to 03, methodology to 05, scholarship to 06 (Commons curation after separate owner adoption), and integration conflicts to 04. Specialists coordinate directly on their interfaces and keep durable decisions in the owner-controlled PR or record. Clara (07) retains existing investigator decision and institutional evidence coordination. Routine adoption administration passes from 04 to 07 only at effective G2 cutover. Research authorization remains with Adam and applicable qualified authorities.

Iris (08) remains a restricted biological advisor. Consult through the currently approved investigator-mediated route. This protocol creates no sender identity, repository write, patient-data access, credential, execution or dispatch permission. Preserve #520's six authorized sender identities and its existing scope. No direct Iris posting is implied.
