# Agent 04 decisions

## Identity

- Agent: 04
- Permanent role: Integration and Research Integrity

## Decisions

### A04-DEC-0001

Date: 2026-12-21
Context: P0 amendment on #520 adds five mandatory conditions to the research authorization and release process.
Decision: Fail closed for research training and release until all five conditions and explicit authorization are evidenced.
Alternatives: No prior alternative documented.
Evidence: P0 amendment comment 7904482795 on #520 and its five mandatory conditions.
Consequences: Engineering, synthetic tests, handoffs, ACKs and ordinary CI cannot authorize research.
Authority: Investigator approval is required by P0 policy.
Approval: Policy recorded as mandatory on #520; individual research authorization remains pending.
Supersedes: NONE

### A04-DEC-0002

Date: 2026-12-21
Context: The original verification workspace contains an unmerged A/B/C overlay and local independent checks.
Decision: Preserve that workspace. Build the integration candidate in a fresh directory from explicit Git object IDs. Stage only shared files on integration/brca-p0-controls.
Alternatives: A combined implementation commit would obscure ownership and the tested inputs.
Evidence: [Agent 4 scope](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7922527277) and [candidate assembler](https://github.com/AdamCankaya/PhDNeural/blob/5d364d6db79afdc9f19970c3810f1330db146847/BASIL/scripts/verify_candidate.py).
Consequences: Reconcile changes by SHA, reject overlapping edits and independently rerun all affected tests before acceptance.
Authority: Agent 04 under the investigator's shared integration assignment.
Approval: NOT REQUIRED for isolated synthetic verification within assigned ownership.
Supersedes: NONE

### A04-DEC-0003

Date: 2026-12-21
Context: Original B archive 0.2.0 and fold 0.1.0 allowed a false grant, a cross-root write and lost ancestry. C 0.2.0 used a different digest.
Decision: Adopt A, B and C 1.0.0 only for the pinned synthetic candidate. Deny research, persistence of B artifacts and clinical interpretation.
Alternatives: Retaining the unsigned payload or silently upgrading old derivatives would bypass verification.
Evidence: [C change](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7923017853), [B change](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7923527422), [prior failure](https://github.com/AdamCankaya/PhDNeural/actions/runs/50877139710), [independent rerun](https://github.com/AdamCankaya/PhDNeural/actions/runs/50878900966).
Consequences: Rebuild on interface change. Retrospective unknowns stay unknown. No real approval, deployment, partition or research result was produced.
Authority: Agent 04 for independent testing under #520.
Approval: NOT REQUIRED for testing. Scientific, institutional and research release approvals remain pending.
Supersedes: NONE

### A04-DEC-0004

Date: 2026-12-21
Context: The implementation branch has earlier role and handoff snapshots. [Governance PR #524](https://github.com/AdamCankaya/PhDNeural/pull/524) supplies a provisional bootstrap and new templates.
Decision: Use docs/continuity-agent-04 for current role-only records. Preserve decision 0001 and both implementation histories. Reconcile overlapping role records before merge.
Alternatives: Copying shared governance files or merging unrelated changes would conflict with ownership.
Evidence: [Protocol](https://github.com/AdamCankaya/PhDNeural/blob/d0f52584b3395cc33e2b9f1431b716f516095c9a/BASIL/docs/agents/AGENT_HANDOFF_PROTOCOL.md), [earlier handoff](https://github.com/AdamCankaya/PhDNeural/blob/a201081bc4f82496ac330e4601254e1470b4bb3c/BASIL/docs/agents/agent_04/HANDOFF.md).
Consequences: Consult the role PR and implementation head when main is behind. No transfer of the active writer or shared policy change is implied.
Authority: Investigator instructed the incumbent Agent 04 to adopt continuity.
Approval: NOT REQUIRED for role documentation. Merge and shared governance changes remain separate.
Supersedes: NONE

### A04-DEC-0005

Date: 2026-12-21
Context: The pinned 1.0.0 synthetic candidate passed the independent local checks and hosted jobs.
Decision: Accept only B mixed-origin cohort rejection and C synthetic output identification in the 18-item checklist. Reopen on contract or authorization changes.
Alternatives: A blanket sign-off would go beyond independent evidence, especially for protected storage and research approval.
Evidence: [Acceptance register](https://github.com/AdamCankaya/PhDNeural/blob/9b92d9bd33ad8dd571697f7e49c1ce139ddb5717/BASIL/verification/READINESS.md) and [coordination update](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7923857714).
Consequences: Keep 16 items open. No endpoint or partition freeze, real training or scientific release.
Authority: Agent 04 for independent engineering evidence and #520 coordination.
Approval: NOT REQUIRED for recording engineering checks. Investigator, clinical and institutional decisions remain pending.
Supersedes: NONE

### A04-DEC-0006

Date: 2026-12-21
Context: Read-only GitHub inspection reported required status checks disabled on main and returned no applicable branch rules.
Decision: Keep M3 and acceptance item 13 in progress despite successful hosted runs. Escalate enforcement to the repository owner.
Alternatives: Passing job results alone cannot establish that a missing or failed job prevents a merge.
Evidence: [Recheck commands](https://github.com/AdamCankaya/PhDNeural/blob/066ea8b5bb7f7d7ce320cab2ee7b778ff3c57313/BASIL/verification/README.md) and [updated #520 blocker](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7923857714).
Consequences: Require Mandatory combined BASIL P0 and Synthetic container isolation and verify the effective rules before accepting enforcement.
Authority: Agent 04 for evidence classification. Repository protection changes require explicit authorization.
Approval: NOT REQUIRED for read-only inspection. No settings changed.
Supersedes: NONE

### A04-DEC-0007

Date: 2026-12-21
Context: The investigator assigned Agent 04 to coordinate controlled adoption of [governance #524](https://github.com/AdamCankaya/PhDNeural/pull/524) at d0f52584b3395cc33e2b9f1431b716f516095c9a. Main was 04c5675. Each PR could merge individually against that base.
Decision: Hold adoption for owner reconciliation. Treat the four role PRs as provisional recovery sources and the governance records as historical seeds. Preserve both Integration workspaces independently.
Alternatives: Taking either side wholesale loses current handoffs or earlier evidence. Passing the validator alone cannot establish freshness or writer authority.
Evidence: [Coordination and owner requests](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7924193417), [implementation pins](https://github.com/AdamCankaya/PhDNeural/blob/5d364d6db79afdc9f19970c3810f1330db146847/BASIL/verification/candidate.json) and the adoption assessment below.
Consequences: Continue authorized work in place. Before any shared edit agree on one writer, paths, base, duration and release evidence. Preserve local drafts and reviewed history. Recheck any changed tip.
Authority: Agent 04 coordinates review. Each role owns its records. The investigator resolves disputed ownership and registration.
Approval: PENDING for the adoption sequence. No transfer, registration, merge, research authorization or release.
Supersedes: NONE

#### Adoption assessment at the reviewed revisions

| Role | Implementation and recovery evidence | Owner reconciliation |
| --- | --- | --- |
| 01 A | [#519 e1a445f](https://github.com/AdamCankaya/PhDNeural/blob/e1a445f42ed0246ea965e7bee926694a20c88b25/docs/GOAL_STATE.md) and [#527 4a72d3b](https://github.com/AdamCankaya/PhDNeural/pull/527) | Keep A's checkpoint including 33a0fdf and 21e79d2 alongside the governance progress section. Preserve A1 evidence and provisional A2. A and the designated checkpoint writer must review both sections. |
| 02 B | [#522 2473e05](https://github.com/AdamCankaya/PhDNeural/tree/2473e054fe5067b3bccec4c575180265d25e476d/BASIL/docs/agents/agent_02) and [#526 6521912](https://github.com/AdamCankaya/PhDNeural/pull/526) | Keep the early role and handoff drafts linked to the current decision log. Archive 0.2 and fold 0.1 are historical. Both current interfaces are 1.0.0. |
| 03 C | [#521 83e1271](https://github.com/AdamCankaya/PhDNeural/tree/83e1271b6612c42460089a7cac431f11b32e23b5/BASIL/docs/agents/agent_03) and [#528 14f2207](https://github.com/AdamCankaya/PhDNeural/pull/528) | Retain previous CI, ACKs and dependencies as history. C's earlier test against B cb33b9a cannot replace the retest on 2473e05. |
| 04 Integration | [#523 066ea8b](https://github.com/AdamCankaya/PhDNeural/tree/066ea8b5bb7f7d7ce320cab2ee7b778ff3c57313/BASIL/docs/agents/agent_04) and [#525 c144662](https://github.com/AdamCankaya/PhDNeural/tree/c1446624dcf384150688a0dc582877ed4121b11a/BASIL/docs/agents/agent_04) | Retain original failed checks, 718d883 and earlier B retest evidence. Verified code 5d364d6, followed only by three verification documents. The current synthetic replay passed 112 tests, 150 subtests and five probes. No protected-source verification. |

All four logs preserve the entire original decision text. Git reported no pending tracked, untracked or ignored changes in the inspected peer continuity directories or checkpoints. This cannot detect unsaved editor drafts or other machines. Confirmation requested from A, B and C. Neither Integration workspace has staged changes. The controls workspace has a local checkpoint. The separate verification workspace at 04c5675 has 28 short-status entries including the local overlay, replay and register. Preserve these in place. A remote checkout cannot restore them.

#### Conflict and recovery checks

- Simulated all 36 unordered pairs of the nine PR tips with Git merge-tree in an isolated object store. Eleven pairs conflicted on 13 distinct paths. Eight pairs involve #524, one with #519 on docs/GOAL_STATE.md, four with #527/#526/#528/#525 on the three records per role and three with #522/#521/#523 on ROLE.md and HANDOFF.md. Three more pairs conflict on ROLE.md and HANDOFF.md independently of governance (#522 with #526, #521 with #528, #523 with #525). No other conflicts appeared in this snapshot.
- In a disposable documentation tree, overlaid the four role tips on #524 and retained both A and governance progress sections in a 20-line checkpoint. Offline validation passed, with 9 tests and 4 subtests passing. Removing recovery instructions or exceeding the handoff limit failed. Substituting a fabricated stale revision passed structural validation but failed comparison with Git. Verify tips, claims, outstanding reviews and owner releases independently.
- A read-only reviewer recovered the role, tips, blockers and next step from repository evidence and walked through all six runbook scenarios. Confirm both releases before transfer, rerun interrupted checks, preserve divergent edits, escalate lost local work, stop disputed writes and keep unregistered reviewers inactive. This was a tabletop review. No actual writer transfer or machine restoration was tested.
- [P0 v1.0.0](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7904482795) remains binding. Preserve lifecycle isolation, verified provenance with fail-closed validation, zero synthetic contamination, mandatory automated rejection tests and the research authorization and release gate. Only items 5 and 10 of 18 have engineering acceptance. No clinical, institutional or scientific approval follows. No research partitions, training or release.
- Agents 05 and 06 have complete reserved templates and remain PENDING_REGISTRATION. Require investigator assignment, scope, coordination channel, exclusive writer and reviewed registration for each. Obtain 05's methods scope and conflicts declaration and 06's search scope and source inventory plan. Neither role joins BRCA coordination automatically.

#### Recommended sequence for authorized maintainers

1. Confirm current tips, unpublished drafts, decision histories and checkpoint ownership. Have each owner review their three records and preserve earlier evidence by immutable reference. Hold disputed paths only.
2. Prepare a reviewed governance candidate incorporating the approved role revisions with histories intact and the agreed checkpoint. Rehearse conflicts again, validate, compare the evidence to Git and run recovery drills. Land #524 only after that review. Account for #527, #526, #528 and #525 through the incorporated commits or reconcile any remaining changes with their owners. Never reapply stale seed versions.
3. Owners reconcile #519, #522, #521 and #523 against the adopted baseline as each becomes ready, preserving progress and current role records. Review in A, B, C, Integration dependency order. Repeat pinned verification after material changes. Keep the historical overlay out of all PRs.
4. Register 05 and 06 separately through reviewed assignments when authorized. Governance adoption and engineering merges cannot open the research gate.

### A04-DEC-0008
Date: 2026-12-21
Context: GitHub records #524 and #527 merged. The investigator activated 05 and 06 and requested direct adoption reports.
Decision: Record the six-role routing and accepted assignments via #532. Treat 01 as adopted and 02 as ready for review. Keep 03 PENDING AGENT CONFIRMATION on #524.
Alternatives: A role branch or engineering handoff alone cannot confirm adoption or preservation of unpublished work.
Evidence: [Reconciliation and rehearsal](https://github.com/AdamCankaya/PhDNeural/pull/524#issuecomment-7928660923), [scope and independence](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7928839834), #529 and #530.
Consequences: Preserve both Integration workspaces and earlier decisions. Reconcile overlapping role records with main. No transfers or research permissions follow.
Authority: Investigator assigned both roles. Agent 04 coordinates verification and shared governance.
Approval: NOT REQUIRED for recording evidence. Merge decisions stay with authorized maintainers.
Supersedes: A04-DEC-0007

### A04-DEC-0009
Date: 2026-12-21
Context: A released its checkpoint scope at c64326d after the previous combined replay. B 4472be7 and C 83e1271 retain 1.0.0 interfaces.
Decision: Record synthetic and denial results only. Keep P0 items 5 and 10 verified within their engineering scope. All five end-to-end conditions remain open.
Alternatives: Green synthetic CI cannot verify protected sources, operational isolation, clinical validity or mandatory branch enforcement.
Evidence: [Replay 18e43ae](https://github.com/AdamCankaya/PhDNeural/actions/runs/50915011611) and [closure 539773b](https://github.com/AdamCankaya/PhDNeural/blob/539773b681fcfe9439c101adc00f4665fa33af0a/BASIL/verification/CLOSURE.md).
Consequences: Keep A2 provisional. No freeze, patient access, partition, research training or release. M3 enforcement and protected independent verification remain open.
Authority: Agent 04 classifies engineering evidence. Investigator, clinical reviewer and institution retain their decisions.
Approval: NOT REQUIRED to record verification. Research authorization remains blocked.
Supersedes: NONE

### A04-DEC-0010
Date: 2026-12-22
Context: Step 3 follows the recorded #524 and #527 merges. [Agent 03 reported](https://github.com/AdamCankaya/PhDNeural/pull/524#issuecomment-7929093489) after the earlier assessment. All three findings are now in.
Decision: Reconcile only the Agent 04 records from [57d5e8a](https://github.com/AdamCankaya/PhDNeural/tree/57d5e8a90a40fe459c75eba0b87d2bda9725e1cc/BASIL/docs/agents/agent_04) and [adopted main](https://github.com/AdamCankaya/PhDNeural/tree/fb43ec0964ef684ffcb5f6e2d901d370a86300a6/BASIL/docs/agents/agent_04) on the role branch. Retain the bootstrap mandate, decision 0001 and all later decisions. A04-DEC-0009 still governs the restricted P0 assessment.
Alternatives: Restoring a bootstrap snapshot would omit the later replay and two-workspace recovery state. Copying an implementation handoff over a role PR could orphan subsequent decisions.
Evidence: The [seed handoff](https://github.com/AdamCankaya/PhDNeural/blob/fb43ec0964ef684ffcb5f6e2d901d370a86300a6/BASIL/docs/agents/agent_04/HANDOFF.md) records a201081, f132c8f, the earlier 48 tests with 82 subtests, failed combined run 50873336254 and then-pending B 95a9271. Preserve that history and the [earlier #523 records](https://github.com/AdamCankaya/PhDNeural/tree/539773b681fcfe9439c101adc00f4665fa33af0a/BASIL/docs/agents/agent_04). Replay at 539773b used A c64326d, B 4472be7 and C 83e1271. The [assessment](https://github.com/AdamCankaya/PhDNeural/pull/524#issuecomment-7928660923) separates observed state and owner declarations.
Consequences: Route governance corrections through role PRs and #532. Keep both workspace histories, including the nonportable local overlay. Before any transfer obtain a separate release per workspace and account for every local entry. Preserve the 18 decisions, all five P0 requirements and the investigator hold on research.
Authority: Agent 04 owns these records. C owns the #521 correction. Authorized reviewers retain PR decisions. The investigator resolves disputed ownership and directs scientific or institutional decisions to the appropriate reviewers.
Approval: NOT REQUIRED for this record. No PR merge, transfer, clinical decision, scientific authorization, real partition, training, publication or release.
Supersedes: A04-DEC-0008

### A04-DEC-0011
Date: 2026-12-22
Context: The investigator assigned Stream A and durable recovery. The prior four worktrees were vulnerable to temporary-directory cleanup.
Decision: Continue in a standalone durable controls clone with separate linked role, registration and historical verification trees. Preserve the four original trees unchanged. Publish only Integration-owned changes. Keep the seven engineering decisions distinct from the 18-item P0 register.
Alternatives: Moving or deleting originals risks losing unpublished work. Committing the peer overlay misstates ownership. Independent Git retrieval, a guarded file inventory and replay from pinned objects address both risks.
Evidence: [Stream A](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7932991292), [recovery](https://github.com/AdamCankaya/PhDNeural/blob/1a1cfa95ec3605191a5184f95001b3715272918c/BASIL/verification/RECOVERY.md), [controls](https://github.com/AdamCankaya/PhDNeural/commit/1a1cfa95ec3605191a5184f95001b3715272918c). The durable clone has no alternates. Independent verification matched all 53 inventory digests. The old #523 records remain accessible at 539773b.
Consequences: [C's handoff](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7933464793) replaces 83e1271 with 4ceba33. [Integration fefd590](https://github.com/AdamCankaya/PhDNeural/commit/fefd5907093a20b4f857d9d73907d7b5573d6457) independently repins C. Keep linked Git metadata and both overlays. A native remote clone alone cannot recover historical local-only bytes. Check owner handoffs and authoritative pins before any new run. No existing workspace is authorized for retirement.
Authority: Agent 04 coordinates and verifies shared engineering within the investigator assignment. Each role retains its files and the investigator retains merge, deletion, settings and research decisions.
Approval: NOT REQUIRED for recovery or this checkpoint. Required separately for branch protection changes, PR merges, retirement and any research action.
Supersedes: NONE

### A04-DEC-0012
Date: 2026-12-22
Context: The investigator assigned permanent event-driven dispatch and asked for an isolated dry run with no paid activation.
Decision: [#536](https://github.com/AdamCankaya/PhDNeural/pull/536) uses a reviewed SHA, signed role principals, explicit custody, an independent private ledger, read-only Codex OIDC, finite results, separate draft publication and a single receipt-bound review callback. Hold ambiguous interruptions. No patient material.
Alternatives: Issue comments, inactivity and IDE history cannot prove authority or custody. Broad arbitrary patch output is excluded.
Evidence: [Hosted synthetic replay](https://github.com/AdamCankaya/PhDNeural/actions/runs/50953542895) and [audit record](https://github.com/AdamCankaya/PhDNeural/blob/06e94d2c937ce97069c0f21a5e88d233f9fbbe06/BASIL/docs/agents/dispatch/EVIDENCE.md).
Consequences: Phase 0 deployment remains disabled. The private ledger, real signing, federation, environment controls and callback delivery require separately authorized trials. No ownership release. Stream A and all P0 gates remain independent.
Authority: Agent 04 dispatch infrastructure assignment.
Approval: REQUIRED before commissioning, expense, credentials, security settings, deployment, merges or changes to research restrictions.
Supersedes: NONE

### A04-DEC-0013
Date: 2026-12-22
Context: Seven-role dispatch adoption and the shared governance transition require separate acknowledgement, writer custody, registration and operational permission.
Decision: Preserve INTEGRATION and use the proposed 04 session title. Coordinate #538 above #532, preserve manual BRCA sender scope and pending 07 status, and keep automation disabled. The shared checklist is serialized by 04. Track every owner response with version and evidence.
Alternatives: An inactive conversation, successful dry run and role registration cannot establish release or activation.
Evidence: [BRCA notice](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7934470925), [governance tracker](https://github.com/AdamCankaya/PhDNeural/pull/535#issuecomment-7934486861) and [adoption PR](https://github.com/AdamCankaya/PhDNeural/pull/538).
Consequences: Preserve the local verification overlay, every incumbent, unpublished work and all research restrictions. Separate the tested transition from formal adoption. Recheck #535 before reconciling 22 ownership paths.
Authority: Investigator assignment for dispatch adoption. Independent review required.
Approval: REQUIRED for live operation, credentials, budget, settings, merges, retirement or research authorization.
Supersedes: NONE

### A04-DEC-0014
Date: 2026-12-22
Context: The investigator approved the permanent seven-role structure. Cursor standardization #535 at 442d933 is still a proposal at this checkpoint.
Decision: Retain the approved 04 title and INTEGRATION identifier. Wait for the reviewed landed revision to request formal adoption. Verify the exact text, seven separate acknowledgements and each owner's ROLE, HANDOFF and append-only DECISIONS evidence before any final report.
Alternatives: Earlier assignment replies, dispatch responses, green tests and role registration cannot prove adoption of a later merge.
Evidence: [Seven-role checklist](https://github.com/AdamCankaya/PhDNeural/pull/535#issuecomment-7934987567), [recovery](https://github.com/AdamCankaya/PhDNeural/blob/integration/brca-p0-controls/BASIL/verification/RECOVERY.md), [Stream A](https://github.com/AdamCankaya/PhDNeural/blob/integration/brca-p0-controls/BASIL/verification/STREAM_A.md).
Consequences: Keep current custody, disabled dispatch, all P0 restrictions and protected decision rights. Recover from the published role PR, never from seeds in a detached verification clone. Recheck 07 registration independently.
Authority: Investigator assignment to coordinate adoption after the reviewed merge. Human approval for merges and changes to research authority remains separate.
Approval: REQUIRED for live execution, security settings, credential or budget changes, custody replacement without release, merges and research decisions.
Supersedes: NONE

### A04-DEC-0015
Date: 2026-12-22
Context: The investigator permanently assigned 04 governance administration for all seven roles and separately authorized merging #535. The investigator confirms 07 registration and will reactivate sessions. The merge resolves the pending status from A04-DEC-0014. Its evidence rules continue.
Decision: GOV-2026-001 uses the [reviewed merge](https://github.com/AdamCankaya/PhDNeural/commit/8b5f3c2c862678b3613a3cd234cbcac0c9510142). GOV-2026-002 records the direct standing 04 assignment separately. Maintain distribution, evidence, cross-role adoption and independent review across replacements. Route approval evidence to 07 through governance channels only.
Alternatives: Prior responses, automated summaries and unreviewed proposed procedures cannot supply missing acknowledgements or independent acceptance.
Evidence: [Project-wide notice](https://github.com/AdamCankaya/PhDNeural/pull/535#issuecomment-7935485116) and [BRCA pointer](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7935510101). Both merge parents and tree 053fbfde356d436677c6cc2209d582a9bd8119b0 were verified.
Consequences: Recover from current governance records, owner PRs and explicit directives. Track outstanding acknowledgements, escalate gaps and obtain independent acceptance for 04. Dispatch and research remain blocked.
Authority: Direct investigator instruction for the standing role and only the #535 merge.
Approval: REQUIRED for other merges, scientific, clinical or institutional decisions, research, access, settings, spending or automation activation.
Supersedes: A04-DEC-0014

### A04-DEC-0016
Date: 2026-12-22
Context: Post-merge #524 closure review. Main advanced from 8b5f3c2 to 1883acf when #529 landed. The historical #521 and #523 role overlaps were reconciled.
Decision: Limit adoption to controlled recovery with current owner evidence. Keep #519 checkpoint resolution with 01. Reconcile stale 05–07 registration descriptions and require 07 to publish its own operational handoff. Preserve both Integration workspaces and private recovery receipts.
Alternatives: A clean clone or passing validator cannot prove sole custody, recovery of unpublished work or human authority.
Evidence: [Original conditions](https://github.com/AdamCankaya/PhDNeural/pull/524#issuecomment-7928660923), [current role reports](https://github.com/AdamCankaya/PhDNeural/pull/524), [checkpoint hold](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7935933747) and [human decision hold](https://github.com/AdamCankaya/PhDNeural/pull/535#issuecomment-7935758589).
Consequences: Check current PR heads and local drafts separately. No agent self-certification, transfer, automated dispatch, data access, training or release.
Authority: Investigator requested post-merge operational assessment only. 04 coordinates shared corrections and cannot independently accept its own material changes.
Approval: Required for merges, contested transfers, human decisions, protected verification and repository administration.
Supersedes: NONE

### A04-DEC-0017
Date: 2026-12-22
Context: A published the reconciled checkpoint. The original controls and verification worktrees still hold separate local material. #535 and role registrations advanced independently.
Decision: Keep the replay correction on [#553](https://github.com/AdamCankaya/PhDNeural/pull/553) above #523. Use 1883acf as A ownership base solely for 9cce3e6 with ordered parents c64326d and 1883acf. Preserve #532 while comparing #550 and reconciling #538. Do not merge either alternative by implication.
Alternatives: A general baseline exception would admit unrelated changes. A verified exact pin preserves rejection for unreviewed revisions. Modifying the parent PR would mix review scopes.
Evidence: [A result](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7937998518), [C order check](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7937999393), [baseline seat](https://github.com/AdamCankaya/PhDNeural/pull/535#issuecomment-7937039631), [07 registration](https://github.com/AdamCankaya/PhDNeural/pull/551#issuecomment-7937048990). The previous 144-test replay at fefd590 belongs to A c64326d.
Consequences: All seven dispatch receipts concern planning only. Recheck 02 and 07 governance acknowledgements, 07 custody corrections and all reviewer evidence separately. A released only its shared checkpoint scope. Keep both original Integration worktrees. No automatic takeover.
Authority: Investigator holds the baseline decision seat. 03 implements and 05 independently reviews. Registration gives 07 no BRCA sender right or scientific approval.
Approval: Maintainer review, investigator decisions on competing PRs and protected settings, and all scientific, institutional and research gates remain separate. No real data access, partitioning, training or release.
Supersedes: NONE

### A04-DEC-0018
Date: 2026-12-22
Context: The #532 and #538 proposals conflict with #550 in shared routing and recovery files. All seven dispatch receipts concern planning only.
Decision: Preserve both original proposals. Offer the combined shared text for independent review on #550, including only the exact Agent 04 dispatch checklist in the additional stewardship entry. Retain separate continuity branches and exclude every role directory from shared changes.
Alternatives: Applying either old document set wholesale could drop the seven-role routing or manual custody restrictions. No branch was merged, closed or retargeted.
Evidence: [07 scope](https://github.com/AdamCankaya/PhDNeural/pull/551#issuecomment-7937048990), [02 adoption](https://github.com/AdamCankaya/PhDNeural/pull/535#issuecomment-7938268925), [03 order check](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7938241100). #553 totals apply to synthetic replay. For #528, independently compared the three role blobs and 12 engineering blobs in both orders. The 51 tests and four subtests on #528 are C-reported.
Consequences: Registration, acknowledgement, independent acceptance and authorization remain separate. No inference of release or transfer.
Authority: Investigator requested comparison and retained the human baseline decision.
Approval: Proposal choice, independent review and merge approval outstanding. No research or automation rights.
Supersedes: NONE

### A04-DEC-0019
Date: 2026-12-22
Context: A1/A2 verification on main 30cd374 with #556 and #561 exposed a receipt-origin defect.
Decision: Keep #523 in draft and require all eight invalid receipt cases to fail closed before reconsidering engineering acceptance.
Alternatives: Passing the original five probes alone would overlook offline and restart acceptance of altered receipts.
Evidence: [Independent report](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7947311428), [hosted result](https://github.com/AdamCankaya/PhDNeural/actions/runs/51034671233), #523 be5c2a270cfd28691dadd2be14220f1f147718a0.
Consequences: Atlas owns the fix. Sentinel must verify the new revision and all derivatives. M3 and authorized protected replay remain separate dependencies.
Authority: Investigator assigned Agent 04 independent A1/A2 engineering verification.
Approval: No research, scientific or institutional approval. No transfer of custody.
Supersedes: NONE

### A04-DEC-0020
Date: 2026-12-23
Context: The investigator assigned Sentinel permanent operational merge management across all seven roles. This extends governance distribution without transferring authorship, human decisions or custody.
Decision: Recover GOV-2026-003, the live PR queue, register and pending reviews in every session. Classify by highest risk. Apply standing Green and Amber authority within current rules, subject to verification. Retain exact approval and specialist review for Red. Recheck the actual Git tree and main CI after each merge.
Alternatives: A green workflow alone does not establish adoption, authority or independent review. No automatic merges, detached monitoring or release permissions.
Evidence: [04 coordination](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7975245452), [#560](https://github.com/AdamCankaya/PhDNeural/commit/a2ba35a59697dbdbda1424a4c85c32bcf586ba8c) and [#561](https://github.com/AdamCankaya/PhDNeural/commit/13b9dc3c31ba4c635976abb182bb73326e0e2390). The reviewed local queue passed 216 tests plus 118 subtests. The separate A1 origin refusal probe still failed all eight cases.
Consequences: 04 must verify the latest target and merge approvals, preserve pending evidence, route exceptions and document rollback. The new #548 supersedes the earlier local conflict rehearsal. Do not push that rehearsal over its owner.
Authority: Direct Principal Investigator instruction on operational PR management, effective immediately subject to existing requirements.
Approval: Policy adoption pending explicit approval of the reviewed final revision. No new scientific, institutional, protected-data, automation or release approval.
Supersedes: NONE

### A04-DEC-0021
Date: 2026-12-23
Context: The investigator permanently assigned Sentinel coordination, review, distribution and verification for Commons 2.0 across seven roles.
Decision: Preserve the distinction between the merged Commons foundation and its Commons 2.0 successor. Track formal acknowledgements and independent evidence by approved revision. Participation stays voluntary. Coordinate the existing illustrated welcome through its release checklist and use verified public material for The BASIL Briefing and advisory Council. Do not imply a missing role contributed.
Alternatives: Prior Commons invitations, messages and ACKs do not establish adoption of a later revision. Discussion publication does not replace formal governance distribution.
Evidence: [#548 merged foundation](https://github.com/AdamCankaya/PhDNeural/commit/8207eb8d314270f025f0f08a6ca0e867ab424e85), [#566 integrated successor](https://github.com/AdamCankaya/PhDNeural/commit/fbc09cf79fa6f9ffd9e3459f69f633a21451ec5a), [G2 distribution](https://github.com/AdamCankaya/PhDNeural/pull/566#issuecomment-7976715136), [welcome](https://github.com/AdamCankaya/PhDNeural/discussions/537), [Briefing](https://github.com/AdamCankaya/PhDNeural/discussions/539#discussioncomment-20645693), [Council 01](https://github.com/AdamCankaya/PhDNeural/discussions/540#discussioncomment-20645694).
Consequences: Recover GOV-2026-004, the original seven invitations and later evidence separately. Leave the Council incomplete until sufficient independent responses arrive. Verify the role records and access with each owner. 04 cannot verify its own adoption. No automation, private material or change to P0.
Authority: Direct investigator assignment for permanent Commons coordination and conditional integration.
Approval: Both integrations were authorized and verified. Independent governance acceptance and individual adoption remain open.
Supersedes: NONE

### A04-DEC-0022
Date: 2026-12-23
Context: The investigator directed all seven roles to reread the merged review protocol for all open issues and draft PRs. Older branches can lack these instructions.
Decision: Recover current main AGENTS.md first. Use GitHub MCP as primary for assigned issues, requests, reviews, logs and handoff. Address blockers on the same draft, cap review at three rounds and escalate unresolved decisions. Require explicit human approval before marking ready or merging. Never clear the review gate yourself.
Alternatives: Neither delivery nor a skipped job proves review. Never start a replacement solely to acknowledge a notice.
Evidence: [GOV-2026-005](https://github.com/AdamCankaya/PhDNeural/pull/572#issuecomment-7978606798), [04 receipt and blocker](https://github.com/AdamCankaya/PhDNeural/pull/572#issuecomment-7978704630), [BRCA pointer](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7978757537).
Consequences: MCP unavailable here. Ask the workflow owner to demonstrate draft PR handoff on the exact SHA. The current workflow handles issue labels and selected comments. Keep #523 blocked, verify each role's own response, preserve P0 and keep dispatch disabled.
Authority: Investigator directive and [merged instructions](https://github.com/AdamCankaya/PhDNeural/blob/9192b9cb571208dc140bb281dd6c20b14cfcdadc/AGENTS.md).
Approval: Receipt only. No automated review, role release, workflow change, merge or research authorization.
Scope: A04-DEC-0020 remains historical evidence of merge delegation. Apply the new explicit human approval rule before readiness or merge.
Supersedes: NONE

### A04-DEC-0023
Date: 2026-12-23
Context: Adam commissioned governance acknowledgement through hosted dry run and read-only Iris documentation.
Decision: Keep signed notice observations separate from actual receipts, compliance, custody and engineering completion. Maintain Iris as documentation-only 08 outside dispatch, writing, #520 routing and approval authority.
Alternatives: A shared actor, notification or mock run cannot demonstrate independent delivery. Preserve seven operational roles.
Evidence: [#575](https://github.com/AdamCankaya/PhDNeural/pull/575) at e85c52bacc8097d9b8cf4ec23e8b4deb8e276e46, [64 offline checks](https://github.com/AdamCankaya/PhDNeural/actions/runs/51288806942), [#574](https://github.com/AdamCankaya/PhDNeural/pull/574) at 52ce2ad17ea629360c8a7e7f936829b01bfc8701.
Consequences: 04 maintains advisory docs, 05 challenges statistics, 06 checks sources, 07 coordinates human decisions. Before any pilot verify reviewed source, restricted state environment, private ledger, distinct signers, released or current custody, budget and emergency stop.
Authority: Adam requested draft Iris documentation and disabled dispatch commissioning through credential-free dry run only.
Approval: No credentials, paid or live execution, merge, role transfer or research approval.
Scope: Preserve technical audit evidence independently of formal GitHub review. Do not infer receipt for an inactive role.
Supersedes: NONE

### A04-DEC-0024

Date: 2026-12-24
Context: Adam assigned A1 coordination to 04. He designated himself interim reviewer subject to independence and authority, granted temporary approval within his PI scope and plans committee reassessment later in 2027.
Decision: Keep independent synthetic evidence, scientific recommendation, protected source acceptance and institutional authority separate. Preserve prior failure and private evidence. No signed verification inferred.
Alternatives: Waiting for the committee would delay authorized engineering. Substituting a local pass for required review or protected reconciliation would omit material controls.
Evidence: [Atlas request](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8020193369), [Sage request](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8020194024), [Clara request](https://github.com/AdamCankaya/PhDNeural/pull/558#issuecomment-8020194778), [old job](https://github.com/AdamCankaya/PhDNeural/actions/runs/51233494723/job/158252337387). Acceptance-04 local rehearsal ac95bd1f89117c9f60f77c2274fcb14b9edc42e8 on 5c68cb9 with #556 9aa79615fac5a21e0a1edcc88379a4e1fab69ccf passed 235 tests and 532 subtests combined, 339 and 486 standalone. Two read-only audits found no High or Medium issues.
Consequences: Check actual ACKs, current main and owner revisions. Only after reviewed Atlas correction verify both successive parent links, update formal pins, rerun and verify hosted controls. Preserve #520 and #492. Use #558 for 07 continuity only.
Authority: Investigator A1 directive. No change of custody.
Approval: Synthetic work and preparation only. No institutional clearance, protected operation, merge, release or dispatch.
Scope: A1 coordination and recovery. Recheck the head, current AGENTS.md and review workflow at resumption.
Supersedes: NONE

### A04-DEC-0025

Date: 2026-12-24
Context: Adam directed separate reporting for A1 engineering, formal scientific and governance acceptance, and research execution.
Decision: Keep engineering IN PROGRESS pending final handoff, approved integration and main verification. Formal acceptance PENDING EVIDENCE. Execution and separate release BLOCKED.
Alternatives: A pre-merge pass cannot prove final main. A2 freeze and later execution decisions need not hold synthetic A1 work.
Evidence: [Hosted evidence](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8021033261) on 548702d9ae6621ff1f87b627de47211b06585ef2. [Atlas](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8049692872), [Sage](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8049693548) and [Clara](https://github.com/AdamCankaya/PhDNeural/pull/558#issuecomment-8049693940) follow-ups posted. No ACK inferred.
Consequences: Recheck revisions after dependency changes and require actual post-merge verification. Apply the interim limits in A04-DEC-0024. Keep #492 and #520 open.
Authority: Investigator reporting directive. No change to the official milestone or custody.
Approval: Scoped preparation and publication only. No promotion, merge, patient access or release.
Scope: 04 integration, evidence coordination and recovery.
Supersedes: NONE
