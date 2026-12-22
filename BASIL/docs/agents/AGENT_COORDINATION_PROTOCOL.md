# Coordination across BASIL roles

## Ownership

Each registered owner maintains its charter, current handoff and append-only decisions via [role branches](AGENT_HANDOFF_PROTOCOL.md). Agent 04 serializes shared updates. Before shared edits agree on one writer, paths, base, duration and release evidence in a reviewed PR or approved coordination channel. Check concurrent PRs and prior relinquishment. Stop on overlapping claims. Do not edit peer files, shared CI or access controls without the responsible owner's coordination. Obtain independent review of Integration's own controls.

Use the investigator and scoped PRs for role registration, dissertation work, disputed ownership or changes outside the preview. At each new phase record the replacement coordination channel and its authority before retiring the old one. Retain historical references.

## Coordination

Keep [#520](https://github.com/AdamCankaya/PhDNeural/issues/520) and [#492](https://github.com/AdamCankaya/PhDNeural/issues/492) open during implementation. Use #520 only for its BRCA preview scope. Preserve A, B, C and INTEGRATION. A sends endpoint and policy changes to B/C, B sends fold contracts to C/A, C sends evaluation interfaces to B/A. Include Integration for cross-track controls. The [05 and 06 registrations](https://github.com/AdamCankaya/PhDNeural/pull/532) cover SCIENTIFIC_REVIEW and SCHOLARSHIP within BRCA scope. RESEARCH_GOVERNANCE (07) uses governance PRs only.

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

Agent 04 INTEGRATION publishes one [revision-specific request](GOVERNANCE_CHANGE_PROTOCOL.md) to the affected roles. Use the authoritative PR for project-wide work, with a BRCA-only pointer on #520 where appropriate. Keep numeric replies and the five-minute active-session cadence. Check immediately on resumption. Never ACK an ACK, place private evidence in a thread or assume a comment wakes a writer. A G3 notice immediately stops the affected activity until compliance can be verified. Route human decisions to the investigator and qualified authorities. The [adoption register](GOVERNANCE_ADOPTION_REGISTER.md) separates notification, acknowledgement and acceptance.
