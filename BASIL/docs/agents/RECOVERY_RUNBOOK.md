# Agent recovery runbook

At startup, resume, recovery after compaction, replacement and the start of any authorized automated execution, check the latest applicable PERSONALITY.md and outstanding [adoption requests](../commons/PERSONALITY_ADOPTION.md) against the [register](../commons/ADOPTION_REGISTER.md) and [governance queue](https://github.com/AdamCankaya/PhDNeural/pull/535). Preserve checkpoint priority, ownership, registration, current work and execution limits. Defer out-of-scope actions.

## Recovery

Start with durable evidence. Read the role record, PERSONALITY.md, handoff, decision log, shared protocols and docs/GOAL_STATE.md. Inspect the actual Git worktree, branch, status, revisions, remotes and relevant PR and issue updates. Preserve uncommitted work. Record discrepancies and evidence before changing files.

Write access transfers only after the previous writer explicitly relinquishes it or the investigator explicitly reassigns it. If the prior session is unavailable, do not infer relinquishment from elapsed time. Request investigator assignment and remain read-only until resolved.

Never automatically reset, clean, force-push, delete worktrees or discard changes. Mark interrupted checks incomplete and rerun them. Recovery records must contain no confidential research information.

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
- Agent 01–04 adoption: inspect the reviewed governance revision read-only and update role-owned records through its continuity branch.
- Agent 05–06 launch: require registration and an investigator-confirmed assignment. Pending status grants no authority.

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
