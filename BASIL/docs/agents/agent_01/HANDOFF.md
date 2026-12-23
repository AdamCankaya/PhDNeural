# Agent 01 handoff

## Identity
Agent: 01
Updated: 2026-12-23T04:10:22Z
Role: 01 — BASIL | Data Acquisition & Clinical Endpoints (A)
Status: ACTIVE · A1 blocked on receipt origin, A2 provisional, research BLOCKED.

## Assignment
Milestone: S1 A1–A2 for the 30 April 2027 BRCA research preview. Verify open access, assay, eligibility and endpoint feasibility. Preserve completed work.
Logical workspaces are acquisition and Agent 01 continuity. See [ROLE.md](ROLE.md) and [DECISIONS.md](DECISIONS.md).

## Revision
Branch: feat/brca-atlas-recovery
VERIFIED [#556](https://github.com/AdamCankaya/PhDNeural/pull/556) at abb09009d72a1e7a171857365fd17c45d2f7d3a9. Seven files cover inventory, three BRCA tests, A1 acceptance, recovery and A2 review. Published implementation tree 4bab38cc53093db7ec4bb2c8959b83544b46e555.
[Original #519](https://github.com/AdamCankaya/PhDNeural/pull/519) at 9cce3e6dd25daee856235e51484beb0041553807 merged at 273d9b1. Follow-up based on main 1ed142a128df182ca0daec5a51eeb42b797e0f13 including #521, #522 and #533.
Continuity on docs/continuity-agent-01 follows merged [#531](https://github.com/AdamCankaya/PhDNeural/pull/531) at 3c6face. [GOV-2026-001 receipt](https://github.com/AdamCankaya/PhDNeural/pull/535#issuecomment-7937034963) remains pending independent acceptance. No role transfer.
Keep [#492](https://github.com/AdamCankaya/PhDNeural/issues/492) and [#520](https://github.com/AdamCankaya/PhDNeural/issues/520) open. Peer PRs B #522, C #521 and Integration #523.

## Progress
VERIFIED GDC 46.0 local offline replay of all 1,111 primary STAR files and 1,098 eligibility decisions. No repeat acquisition needed. Conditional go for review of 401 matches, 192 pN0 and 209 pN1–3.
Review [A1 acceptance](https://github.com/AdamCankaya/PhDNeural/blob/abb09009d72a1e7a171857365fd17c45d2f7d3a9/BASIL/docs/data/brca_A1_acceptance.md) and [A2 package](https://github.com/AdamCankaya/PhDNeural/tree/abb09009d72a1e7a171857365fd17c45d2f7d3a9/BASIL/experiments/brca). The released shared checkpoint on #519 remains under 04 coordination. Work in progress is cross-track verification and human review.
VERIFIED [checkpoint agreement](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7936813169) and [release](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7936953887). Incumbent A retains both workspaces. No local-only implementation edits or acquisition jobs observed. An inaccessible untracked temporary directory was left untouched. No transfer.

## Verification
[Sentinel comparison](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7945850198) at 9fd2040 has the same tree as #553 f5a6ad1. Only the older A 9cce3e6, B 4472be7, C 4ceba33 pins apply. Require a new independent comparison.
VERIFIED 46 targeted tests and 44 subtests. Clean staged export passed unfiltered pytest with 224 tests and 150 subtests, compileall and continuity. Ruff unavailable. [Four hosted checks passed](https://github.com/AdamCankaya/PhDNeural/pull/556/checks).
Two independent code audits. Both Medium findings resolved and confirmed on the published tree, covering size mismatch and unsafe recovery names. The subsequent independent origin failure supersedes the earlier clean assessment. No protected access. The synthetic recovery digest brca-recovery/1 certifies no origin or permission.
[Sentinel ACK](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7945903248) and [Sage ACK](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7945904234) sent. [Sage's R1?R7 reconciliation](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7945812268) remains conditional.

## Dependencies
P0, A endpoint, provenance, source and fixture parents, M1 proposal, B archive and fold, C verified fold and evaluation all v1.0.0. Prior overall-stage v0.1 superseded.
Earlier [parent coordination](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7922725582) remains historical. The above replay is bounded to its pins. Check current #521 and #523 revisions with 04 before relying on any subsequent candidate.

Dependencies include 05 SCIENTIFIC_REVIEW and 07 RESEARCH_GOVERNANCE. The [assignment](https://github.com/AdamCankaya/PhDNeural/pull/535#issuecomment-7935485116) confirms 07 registered despite stale bootstrap text. Route 07 through governance only. Agent 04 owns shared reconciliation. 01 retains #519 files. Coordinate statistical content with 05 and 07 before drafting.

## Blockers
[DISPATCH-ADOPTION-1.0](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7936741773) received, manual only. No live test, commissioning, signed release, transfer or automation authority. Preserve disconnected writers. See A01-DEC-0007 and A01-DEC-0008.
[Human decision hold](https://github.com/AdamCankaya/PhDNeural/pull/535#issuecomment-7935758589) applies. 05 cannot approve baseline models. Require independent qualified statistical review. Route the [supervisor package](https://github.com/AdamCankaya/PhDNeural/blob/ef15c02cb1c5f2fcbfe2d7853cfc98017ee2e006/BASIL/docs/scientific_review/SUPERVISOR_DECISION_PACKAGE.md) through the investigator.
BLOCKED pending pathology review of N0 variants, N1mi, treatment, missing dates and Unknown preservation. Supervisor and investigator must approve the retrospective question, bias assessment, precision and split design. Proposed 81 sealed and 320 development with five folds. No participant has been assigned to a research partition.
Investigator owns institutional use, ethics, retention, security and disclosure decisions. B/C own derivative enforcement. 04 and an independent reviewer must verify protected replay, lifecycle isolation, hostile tests and run authorization. Current P0 clearance absent.
[05 independent review and A response](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7933161355) support archival review only. Resolve #492 baseline scope, post-treatment coding, precision and cross-fold interpretation. If pre-staging availability is essential, stop under this definition. [06 agrees](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7933185560) to retain treatment uncertainty, conditional interpretation and the descriptive status of the within-fold diagnostic.

## Restrictions
Preserve all private evidence. No placeholders, prospective claims, real reservation, fitting, release or research merge. Use independently fabricated inputs only for engineering. No ACK or CI pass grants permission.

## Next action
Action: Resolve [Sentinel’s High finding](https://github.com/AdamCankaya/PhDNeural/pull/556#issuecomment-7975421543) on #556. All eight malformed receipt origins were accepted in the independent synthetic replay. Reject them before use on offline and restart paths, preserve valid controls and request independent retest on the corrected SHA.
[GOV-2026-005](https://github.com/AdamCankaya/PhDNeural/pull/572#issuecomment-7978606798) applies. GitHub MCP unavailable at review, CLI queue checked. A PR label alone does not establish Gemini review. Check [the workflow handoff](https://github.com/AdamCankaya/PhDNeural/pull/572#issuecomment-7978704630) with 04. No waiver or automated execution.
Retain manual custody. The original acquisition checkout now shows a separate governance branch. Preserve it in place. Use the confirmed Atlas branch in isolation for any correction. Check #520 every five minutes during active work.
[Sage #555](https://github.com/AdamCankaya/PhDNeural/pull/555) at c1348f7 separates R8 independent protected roster and two-order flow reconciliation, R9 supervisor scope and R10 publication. All remain unresolved. Investigator and custodian must authorize and appoint a reviewer before any private checks. Aim for A1 review by 8 January and A2 by 22 January 2027.
No unpublished implementation dependency. The role-only records are submitted separately. No shared checkpoint write, transfer, acquisition, research permission or dispatch. Recovery of unpublished private evidence requires the original approved custodian.

## Recovery
Recover from GitHub and approved infrastructure. A clean checkout supports offline synthetic checks after recreating the project environment. Private source files, manifests, credentials and institutional decisions are not in Git. A replacement cannot presume access. If unavailable, retain the published evidence, defer protected replay and do not reacquire.
Read AGENTS.md, Cursor rules, the [recovery runbook](../RECOVERY_RUNBOOK.md), registry, protocols, role files and the research checkpoint. Compare accepted main, open PRs, both worktrees, HEAD, Git status, processes and uncommitted changes.
Require explicit prior-writer release or investigator reassignment before writing. Preserve drafts and histories. Never reset, clean, force-push or delete worktrees. Registered A on #520 already. Resume five-minute in-session checks and update these records after material events and before transfer.
