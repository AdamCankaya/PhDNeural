# Dispatch and recovery

## Capability status

The repository audit found coordination protocols and manual recovery instructions. It did not establish an end-to-end automatic agent dispatch system. Accordingly, automatic dispatch, execution lease acquisition, duplicate-writer prevention, automated notifications and operational emergency disable procedures are **not verified as implemented or operational**. Do not represent them as enabled.

| Capability | Status from inspected repository |
|---|---|
| Permanent role definitions 01–07 | Defined in current governance; role registration remains governed by its evidence |
| Agent 07 role definition | Investigator confirmed registration. No automatic dispatch or research approval. |
| Manual session continuation | Documented |
| Replacement-session initialization | Documented in governance prompt and handoff protocol |
| Automatic role execution | Not verified |
| Execution ownership acquisition and release | Explicit ownership coordination is documented; automated leases not verified |
| Duplicate-writer prevention | Manual ownership checks documented; automated prevention not verified |
| Agent reactivation | Manual coordination is documented; automated reactivation not verified |
| Dependency handling and completion notification | Manual coordination applies; automated behavior not verified |
| Recovery after interruption | Manual recovery runbook applies |
| Budget enforcement and automatic emergency disable | Not verified |

Statuses distinguish a proposal from implementation, testing, authorization, enablement and operation. A capability advances only when its evidence is recorded by the responsible owner and independently verified where required. Role existence does not imply registration, automation or research authorization.

## Manual continuity lifecycle

```mermaid
flowchart TD
    A[Existing role session] --> B[Record handoff and exact next action]
    B --> C[End or lose session]
    C --> D[Replacement session reads charter, handoff and decisions]
    D --> E[Check checkpoint, branch, worktree, HEAD and status]
    E --> F{Writer ownership released?}
    F -- No --> G[Wait and coordinate with current owner]
    F -- Yes --> H[Confirm dependencies and assignment]
    H --> I[Resume authorized work]
    I --> J[Record evidence and next handoff]
```

Text alternative: a role records its state before ending. A replacement reads permanent role records, checks repository state and dependencies, and confirms writer release before resuming. It records a new handoff after work.

## Automatic dispatch lifecycle

The flow below describes gates that a future authorized dispatcher would need. It does not assert that an implementation exists.

```mermaid
flowchart TD
    A[Proposed request] --> B[Validate permanent role and assignment]
    B --> C[Check authorization, budget and dependencies]
    C --> D{All gates evidenced and enabled?}
    D -- No --> E[Stop and notify coordinating human]
    D -- Yes --> F[Acquire exclusive execution ownership]
    F --> G[Run scoped task]
    G --> H[Verify completion and record evidence]
    H --> I[Release ownership and notify]
    G --> J{Interruption or emergency?}
    J -- Yes --> K[Disable dispatch and preserve state]
    K --> E
```

Text alternative: dispatch would validate identity, scope, authorization, budget and dependencies, then acquire exclusive ownership. Failure at any gate stops execution. Completion requires evidence and release. Interruption routes through a disable path. This lifecycle is proposed, not verified operational behavior.

## Recovery and safety boundaries

For a lost or replaced session, use the [recovery runbook](RECOVERY_RUNBOOK.md), [handoff protocol](AGENT_HANDOFF_PROTOCOL.md) and role-local handoff. Preserve unpublished drafts and unique history. Check active PRs, issue coordination and worktree ownership before editing shared paths. A branch name alone does not grant ownership.

If automated execution is ever introduced, its owner must document and test exclusive acquisition, explicit release, duplicate-writer rejection, interruption recovery, dependency failure, completion notification, authorization and budget boundaries, and a human-controlled emergency disable. Agent 04 coordinates technical controls and independent verification. Human research approval remains outside agent authority.

## Evidence needed for a status change

Record **proposed** for a design, **implemented** for reviewed code, **tested** for reproducible test evidence, **authorized** for documented scope and budget, **enabled** for verified configuration and **operational** only for an authorized end-to-end run including failure recovery. Track each separately. No role is currently marked eligible for automatic execution.

On suspected duplication or overspend, halt new requests, alert 04 and the investigator and preserve run references. An authorized operator cancels affected runs and disables the relevant trigger if one exists. Reconcile outputs, revoke stale claims under investigator direction and require fresh authorization before resumption. Never substitute a local schedule.
