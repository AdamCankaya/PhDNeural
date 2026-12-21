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
