# Session handoff protocol

At startup, resume, recovery after compaction, replacement and the start of any authorized automated execution, check the latest applicable PERSONALITY.md and outstanding [adoption requests](../commons/PERSONALITY_ADOPTION.md) against the [register](../commons/ADOPTION_REGISTER.md) and [governance queue](https://github.com/AdamCankaya/PhDNeural/pull/535). Preserve checkpoint priority, ownership, registration, current work and execution limits. Defer out-of-scope actions.

## Startup

1. Declare the role ID, logical workspace, assignment and intended write scope. If unknown, stay read-only. Read AGENTS.md, applicable Cursor rules, [registry](AGENT_REGISTRY.md), [coordination](AGENT_COORDINATION_PROTOCOL.md), [recovery](RECOVERY_RUNBOOK.md), the role's ROLE.md, PERSONALITY.md, HANDOFF.md and DECISIONS.md, and [project checkpoint](../../../docs/GOAL_STATE.md).
2. Run `git worktree list --porcelain`, `git rev-parse --show-toplevel`, `git status --short --branch`, `git branch --show-current` and `git rev-parse HEAD` locally for both workspaces. Check staged, unstaged and untracked work without printing private content. A detached HEAD, missing branch or unexpected worktree requires reconciliation.
3. Refresh published refs when available. Compare accepted main, open continuity PR, research head, prior progress files, test evidence and issue updates. Read applicable plans and the full relevant coordination thread. Record stale or unavailable sources as unknown. Git establishes file state, explicit decisions establish authorization. Apply the strictest restriction until conflicts are resolved.
4. Report the recovered scope, revision, blockers, missing replies and next action. Require explicit previous-writer relinquishment or investigator-confirmed reassignment for each workspace before writing. Verify no pending process can still modify it. Silence, an old timestamp or a shared login proves nothing.

## Dispatch custody

Follow [dispatch adoption](DISPATCH_ADOPTION.md). Retain existing local custody. Link the version-specific ACK or blocker and record the previous writer, verified branch and SHA, active jobs, unpublished work status and next step for every workspace. Keep logical workspace names public and private details local. An ACK is independent of release. A replacement requires preserved evidence, explicit relinquishment and receiving confirmation or investigator-led recovery.

After approval only, verify a signed claim before any write. Renew the same session before continuing. Before release, stop affected writers, verify published recovery for each workspace, account for excluded files, update the handoff and append material decisions. Check the server receipt before transferring. No credentials, signing material or private state in handoffs.

## Checkpoints

- Keep permanent mandates in ROLE.md and current assignments in HANDOFF.md. Use the [handoff template](templates/HANDOFF_TEMPLATE.md) after material decisions, milestones, contract changes, tests, audits, failures and before any planned transfer. Use UTC to the second and at most 59 physical lines. Include a concrete next command or action, dependencies and responsible owners.
- Separate observed HEAD, published implementation, independently verified implementation and uncommitted work. Cite a prior implementation revision, never the commit being written. Record scope, result, skipped checks and reviewer evidence. Use VERIFIED for checked evidence, REPORTED for attributed claims, UNKNOWN for gaps and BLOCKED for unmet gates. Do not translate engineering success into scientific approval.
- Append material choices using the [decision template](templates/DECISION_LOG_TEMPLATE.md). Allocate increasing role-local IDs. Keep dates, alternatives, authority and approval evidence. Correct a decision with a later entry referencing the earlier ID in Supersedes. Keep earlier entries intact. Separate proposals from adopted policy.
- Preserve the project checkpoint and compaction rules in AGENTS.md. Capture a safe resume instruction early. At exhaustion stop writes except required checkpoints, report incomplete work and transfer via the [replacement prompt](templates/REPLACEMENT_PROMPT.md). For an abrupt loss recover from the last durable evidence.

## Publication

1. Use a separate documentation worktree per role with branch `docs/continuity-agent-NN` (NN = 01 through 07). Inspect existing branches, open PRs and worktrees before creation. Create from fresh origin/main after adoption. If already present reconcile the existing branch first. Never overwrite a predecessor. Agent 07 was registered by investigator directive. Its role-owned continuity branch is `docs/continuity-agent-07`. Registration does not establish a sender identifier, active writer, human authority or research approval. Agent 07 must confirm ownership and assignment in its role-only PR.
2. Stage only the role's records. Review the staged content for confidentiality, validate offline and publish safe changes to the role branch with a reviewed PR to main. Keep implementation commits on their authorized research branches. Record pending PRs as provisional and resolve conflicts by preserving both histories. Agent 04 handles shared governance separately.
3. Before transfer, checkpoint any safe reviewed implementation through the existing authorized workflow. Describe remaining local changes without private content. Identify the last durable revisions and unresolved items. Confirm relinquishment with role, logical workspaces, branch tips, time and recipient in the reviewed transfer record or investigator channel. Stop writing after release.
4. If offline, mark publication pending and disclose the local-only loss risk. Do not claim a replacement on another machine can recover unpublished work. A successor checks open PRs as well as main and confirms receipt before resuming.

If a profile is missing on a historical branch, consult the approved governance revision read-only. Verify the name, ID and charter before speaking for a role. Defer identity use if unresolved. Profiles and Commons posts grant no authority.

## Mandatory governance comparison

Every incumbent, replacement, newly registered role and authorized automation follows the [change protocol](GOVERNANCE_CHANGE_PROTOCOL.md) before resuming. This includes recovery after context exhaustion, workstation replacement or interruption. Read the [register](GOVERNANCE_ADOPTION_REGISTER.md), compare the current authority with your last evidenced revision, retrieve replies and open requests, and check whether the task and custody still comply. Reconcile your own ROLE, HANDOFF and DECISIONS on the separate role branch. Preserve prior decision IDs. Reply once with the [acknowledgement template](templates/GOVERNANCE_ACK_TEMPLATE.md) or report a blocker before proceeding. Stop noncompliant activity, including any G3 risk.

## Temporary group activation and handoff

Use the existing assignment record. Retrieve exact and ALL requests, governance PR replies and unresolved blockers at session start. Link prior evidence and record only changed facts. Preserve every incumbent. No message activates an inactive session.

| Record | Required fields |
|---|---|
| Activation | Group ID distinct from milestone, bounded purpose, authorized lead, participants, accountable deliverable owner, permitted files and exclusions |
| Dependency | Assignment ID, source revision, predecessor, recipient, permitted channel, numeric reply, next review time, unresolved dissent and escalation route |
| Assurance | Non-producing reviewer, qualifications and conflict check, exact head, criteria, disposition and evidence |
| Interruption | Branch, last verified revision, unpublished work, outstanding requests, custody evidence, next safe action and rollback |
| Closure | Result or suspension reason, unresolved owner, next review, recipient and evidence of receipt |

On restart verify the exact revision, prior writer release and receiver acceptance or supervised reassignment before replacement writes. Recheck all gates after a head change. Closing a group neither releases a workspace nor grants research authority.
