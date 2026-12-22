# Agent 04 handoff

## Identity

Agent: 04
Updated: 2026-12-22T05:23:59Z
Role: 04 — BASIL | Integration, Automation & Research Integrity (INTEGRATION)
- Status: ACTIVE. Incumbent Agent 04. No writer transfer. Use durable workspaces only. All four original worktrees are preserved. No writes there.

## Assignment

Milestone: Coordinate [Stream A](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7932991292) A-1 through A-7 for [#492](https://github.com/AdamCankaya/PhDNeural/issues/492) and [#520](https://github.com/AdamCankaya/PhDNeural/issues/520) independently of P0.
- Permanent coordinator for all governance adoption 01–07. Retain Stream A, dispatch, independent A/B/C verification, P0 and the 18-item register.

## Revision

Branch: docs/continuity-agent-04 for records. Keep integration/brca-p0-controls (#523), integration/brca-p0-verification (preserved overlay) and verification/a-checkpoint-replay-04 (#553) separate.
- [#553](https://github.com/AdamCankaya/PhDNeural/pull/553) verification/a-checkpoint-replay-04 at 5b1a6dcb72fb83771ee03d258257bca934e73e1d above #523 75a63251e831e84f08b4130f0f48c20cb9cf6e01. Read [Stream A](https://github.com/AdamCankaya/PhDNeural/blob/5b1a6dcb72fb83771ee03d258257bca934e73e1d/BASIL/verification/STREAM_A.md), READINESS, CLOSURE and RECOVERY.
- Reconciled 539773b with fb43ec0 as 5ef19aa, no role delta. Historical replay base 04c56753d59aca772ce1c71de789efb01d35f948. Authoritative 04 records on [#525](https://github.com/AdamCankaya/PhDNeural/pull/525). Keep role and implementation histories separate.
- #524 d0f5258 landed as c29347e. #527 landed as fb43ec0. [#525](https://github.com/AdamCankaya/PhDNeural/pull/525) reconciles that baseline with 57d5e8a and preserves 0001–0009. See [0010](DECISIONS.md#a04-dec-0010) for historical snapshots.

## Progress

- P0 1.0.0 issued in 7904482795. Initial gate, legacy quarantine, Docker and runner b6ce073 and f132c8f. C migration 2518582. Prior f32c9bf correctly failed on B cb33b9a. B 1.0.0 supersedes those archive/fold assumptions.
- VERIFIED synthetic engineering H1–H4 and M1–M2 for the pinned paths. M3 ran successfully. BLOCKED for enforcement. GitHub reported main required status checks disabled and no applicable branch rules. Settings unchanged. Only mixed-origin cohort refusal and C synthetic output identification are checked in the 18-item register.
- Durable controls has one local docs/GOAL_STATE.md. Linked verification has 28 local entries expanding to 53 matched files including 47 peer copies and six QA and checkpoint files. Never stage. Preserve private agent04-preservation metadata, original overlay and common Git directory. Escalate missing files.
- Role branch and #532 docs/brca-agent-registration are linked to the durable clone. Published release procedure in #520 comment 7933513895. No other 04 writer. No actual release or retirement. No settings changed.

## Verification

- #553 synthetic verification only. Locked Python 3.14.8 passed validation, compilation, 106 tests and 366 subtests. Combined 155 tests, 407 subtests, zero skips and five probes passed. [P0 and Docker](https://github.com/AdamCankaya/PhDNeural/actions/runs/50978360659) and [unit and continuity](https://github.com/AdamCankaya/PhDNeural/actions/runs/50978360744) passed. Fabricated inputs only.
- All four [#523 checks](https://github.com/AdamCankaya/PhDNeural/actions/runs/50948942966) including the [unit and continuity run](https://github.com/AdamCankaya/PhDNeural/actions/runs/50948942822) passed at fefd590. Recheck exact heads. Local Docker unavailable. Historical replay 50915842588.
- [A #519](https://github.com/AdamCankaya/PhDNeural/pull/519) 9cce3e6dd25daee856235e51484beb0041553807 endpoint and provenance 1.0.0. [B #522](https://github.com/AdamCankaya/PhDNeural/pull/522) 4472be7c426c5d558656b3f75d020d0ad28c324a memory archive and fold 1.0.0. [C #521](https://github.com/AdamCankaya/PhDNeural/pull/521) 4ceba33d43ea62dffefa6e5de96f33f7e5ad4478 model and evaluation 1.0.0.
- [Dispatch #536](https://github.com/AdamCankaya/PhDNeural/pull/536) on infra/basil-agent-dispatch-04 at 06e94d2c937ce97069c0f21a5e88d233f9fbbe06. Local checkpoint only unstaged. Dispatch v1.0 disabled. [Hosted synthetic](https://github.com/AdamCankaya/PhDNeural/actions/runs/50953542895) 34 tests passed, no calls or remote writes. Local full 85 tests and 15 subtests. Two audits rechecked. See A04-DEC-0012.
- Full-history detached recovery at fefd590 used a fresh locked environment. Same 95/366 and 144/407 with five probe passes and clean status. Independent repeat passed using a unique test directory. Keep this rehearsal read-only. [05 and 06 accepted](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7928839834). #530 and #534 merged by fbcabf2.

- [Step 3](https://github.com/AdamCankaya/PhDNeural/pull/524#issuecomment-7928660923) reports received. #529 and #530 landed. Recheck #531, #526, #528, #552, #549 and #551 against main 1883acf. #554 is a separate 06 proposal. 07 is registered for governance only. Confirm unpublished material privately before recovery. Keep #533 independent.
## Dependencies

- P0 ACKs A 7904504476, B 7923180352, C 7922573556. Integration ACKs A 7922804311, C 7923149180, B 7923556225. A and B acknowledged C. A acknowledged B at 7923758744. C ACK to B 7923527422 is 7923819095. No known 1.0.0 ACK remains outstanding. [Retest and blockers](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7923857714).

- #520 A 7933163879, C 7933165319, 05 7933176152 and 06 7933187834. C retained ownership and replaced 83e1271 at 7933464793. The 12 engineering files match and both historical role overlaps are resolved. C COMPLETE 7933923052 for unchanged 4ceba33. Repository administrator must approve M3 settings. Independent maintainer reviews and exact-head merge approvals remain separate.

## Blockers
- #538 c6fbbc1 docs/dispatch-adoption-04 above #532. Seven dispatch receipts, no transfer or live activation. #550 504cb05 and a6a8cbf reconcile ownership and four overlapping files for comparison, 85 tests plus 33 subtests. Preserve all original proposals and existing workspaces.
- GOV-2026-001 G2 [request](https://github.com/AdamCankaya/PhDNeural/pull/535#issuecomment-7935485116) at 8b5f3c2c862678b3613a3cd234cbcac0c9510142. #535 merged. 04 reviewed, independent acceptance pending. Check other replies live. 07 registered, governance only. GOV-2026-002 assigns permanent coordination to 04.
- [#524 closure](https://github.com/AdamCankaya/PhDNeural/pull/524#issuecomment-7936554011) CONDITIONAL GO. Investigator holds baseline decision (#535 7937039631). #526 1f31a4ef and [02 ACK](https://github.com/AdamCankaya/PhDNeural/pull/535#issuecomment-7938268925) make six GOV receipts. 07 still needs a GOV reply, corrected status and private custody check. A released only its #519 checkpoint scope.

## Restrictions

- BLOCKED for endpoint or partition freeze, patient access, real splits, training and release. Use only fabricated fixtures in testing. No merges, protection edits or private artifacts. Synthetic success cannot authorize research.

## Next action

Action: Check custody, governance/permanent-adoption-04 docs/GOAL_STATE.md, #524/#535/#520/#492 and all current tips. [C order check](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7938241100) matched #528 07a891960d058d46b668781f5c148412301fad9a. Rehearse changes to #550 plus role tips and #536, verify 07 receipt and secure independent reviews. Keep M3 open until enforced.

## Recovery

Read AGENTS.md, the adopted [protocol](../README.md), registry, handoff rules, recovery runbook, [ROLE.md](ROLE.md), [DECISIONS.md](DECISIONS.md) and each local checkpoint. Inspect both worktrees, tips, staged, unstaged and untracked changes. Require release or reassignment per workspace before replacement. Escalate missing local work. Never reset, clean, discard, force-push or merge automatically.
