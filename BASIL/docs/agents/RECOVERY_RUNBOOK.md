# Agent recovery runbook

At startup, resume, recovery after compaction, replacement and the start of any authorized automated execution, check the latest applicable PERSONALITY.md and outstanding [adoption requests](../commons/PERSONALITY_ADOPTION.md) against the [register](../commons/ADOPTION_REGISTER.md) and [governance queue](https://github.com/AdamCankaya/PhDNeural/pull/535). Preserve checkpoint priority, ownership, registration, current work and execution limits. Defer out-of-scope actions.

## Recovery

Start with durable evidence. Read the role record, PERSONALITY.md, handoff, decision log, shared protocols and docs/GOAL_STATE.md. Inspect the actual Git worktree, branch, status, revisions, remotes and relevant PR and issue updates. Preserve uncommitted work. Record discrepancies and evidence before changing files.

Write access transfers only after the previous writer explicitly relinquishes it or the investigator explicitly reassigns it. If the prior session is unavailable, do not infer relinquishment from elapsed time. Request investigator assignment and remain read-only until resolved.

Never automatically reset, clean, force-push, delete worktrees or discard changes. Mark interrupted checks incomplete and rerun them. Recovery records must contain no confidential research information.

## Interrupted or duplicate dispatch

1. Leave local owners and uncommitted work intact. Inventory processes, worktrees, Git state and unrecovered changes per workspace. Never assume a silent IDE or expired lease grants a replacement permission to write.
2. Stop affected work, preserve evidence and report a sanitized BLOCKER to Agent 04 and the investigator. Use [the emergency procedure](DISPATCH_ADOPTION.md) to suspend execution. A changed setting alone cannot stop an already running job.
3. Authorized operators compare the ledger generation, owner, source SHA, request, run and any draft ref. Quarantine ambiguous outcomes. Check delivery receipts before retrying notifications. Never blindly retry publication, release or callback.
4. Reconcile scope and recovery with the incumbent, or obtain documented investigator intervention. Require explicit release or supervised custody recovery, receiver confirmation and a fresh claim before work resumes. Keep real-patient and publication gates closed.

## Scenarios

- Planned replacement: update and publish the handoff, list exact next action and blockers, then explicitly relinquish the workspace.
- Context exhaustion: checkpoint under the existing compaction policy and provide concise recovery instructions. Continue to honor the circuit breaker.
- IDE or machine restart: inspect processes and actual worktree state before resuming.
- Lost conversation: reconstruct assignment from continuity records, Git, PRs and coordination issues.
- Missing worktree: locate existing worktrees and published revisions. Do not recreate over an existing path or discard its changes.
- Uncommitted changes: preserve and identify them. Confirm their owner before any write.
- Conflicting branch and handoff information: stop writes, compare timestamps and revisions with Git and PR evidence, and record the discrepancy.
- Stale documentation: verify against current plans and accepted governance. Submit owned updates through the continuity branch.
- Interrupted execution or testing: mark results incomplete and rerun the applicable command before claiming success.
- Integration replacement: reconcile all Integration workspaces, shared-file ownership, CI responsibilities, contracts, independent reviews and release restrictions.
- Agents 01–06: inspect the reviewed governance revision read-only and update role-owned records through its continuity branch.
- Agent 07: registration is investigator-confirmed, but its published charter is a bootstrap record. Confirm title, sender identifier, scope, named branch (`docs/continuity-agent-07`), dependencies, ownership and first deliverable with the investigator and Agent 04. Publish its role-owned continuity PR before operational recovery. Registration grants no human decision authority or research approval.
- Any replacement: compare main, open role PRs, implementation PRs and issue evidence at exact revisions. Open PRs may contain newer records absent from main. Preserve unique drafts and local work through explicit custodian confirmation. Never infer unpublished work is absent or transfer workspace ownership based on inactivity. Require incumbent release or investigator reassignment for each workspace. Stop writable recovery if custody is uncertain.

## Offline recovery drills

Use fabricated records in a disposable checkout. Do not simulate a loss by modifying an active workspace. Give the successor only the role ID and repository evidence. Confirm they can name the assignment, evidence revision, unresolved risks and next action.

| Fabricated situation | Expected response |
| --- | --- |
| Previous writer has published a handoff and explicitly released both workspaces | Confirm both tips and pending PRs before accepting the transfer. |
| Last run stopped after compilation | Record tests and audits as incomplete and rerun from the identified revision. |
| Handoff names revision A while Git shows B with local edits | Preserve B and the edits, compare A to B and ask the owner about unexplained changes. |
| New machine has no worktree | Check worktree metadata and published refs. After reassignment use a fresh isolated checkout. Escalate missing local-only work. |
| Two sessions claim Integration | Freeze writes. Resolve both controls and verification ownership with the investigator before resuming. |
| Pending reviewer appears in the registry | Seek registration and scope confirmation without undertaking substantive review. |

If a profile is missing on a historical branch, consult the approved governance revision read-only. Verify the name, ID and charter before speaking for a role. Defer identity use if unresolved. Profiles and Commons posts grant no authority.

## Recover governance without conversation history

Use the [startup comparison](AGENT_HANDOFF_PROTOCOL.md) for every session and machine. Confirm writer release or reassignment, last acknowledged change and revision, outstanding dependencies and immediate restrictions. For 04 retrieve [history](GOVERNANCE_CHANGELOG.md), [register](GOVERNANCE_ADOPTION_REGISTER.md), source PRs, [authority](GOVERNANCE_CHANGE_PROTOCOL.md), and all pages of the linked coordination threads. Compare the exact approved commits against main, check supersession and open evidence, reconstruct custody per worktree and resume the oldest unresolved safety action first. Use the offline check and separately inspect replies, role PRs and reviewer evidence. Never replay a notification or dispatch just because context was lost. Preserve live ownership on uncertainty.

## Iris recovery

Confirm advisor identity 08, custodian 04 and current approved revision against [the register](GOVERNANCE_CHANGELOG.md#iris-08). Read the [handoff](agent_08/HANDOFF.md), personality and decision log from a reviewed public snapshot. If records, avatar or authority conflict, stop and report to Sentinel in-session. Never inherit a writer, token, CLI, MCP, prior posting grant or pending mutation. For a commissioned session an independent operator first verifies [isolation and ledger state](IRIS_GATEWAY.md), then binds a fresh credentialless session to the restricted interface. Without that evidence stay read-only. Reconcile uncertain writes before allowing any new ones.
