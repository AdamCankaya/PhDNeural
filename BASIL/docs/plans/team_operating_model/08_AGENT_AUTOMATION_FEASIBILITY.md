# Agent Automation Feasibility

**DRAFT — PROPOSED OPERATING MODEL — NOT YET ADOPTED**

## Purpose

Use current tools for human-directed coordination and evidence retrieval. Add automation only when a documented coordination problem cannot be addressed through existing protocols and the proposed mechanism has a bounded owner, permission set, maintenance plan, cost, and failure mode.

A GitHub notification or message does not prove that an inactive Codex session woke, received a task, retained custody, or completed work.

## Existing platform capabilities and limits

| Capability | State | Practical boundary |
|---|---|---|
| GitHub issue and PR reading through GitHub MCP | Available in the current connected environment | Use for live project state. Availability does not grant write permission |
| GitHub mentions and notification inbox | Available to configured GitHub accounts | Reaches account notification settings, not an inactive local agent session |
| Issue assignees and reviewer requests | Available when configured | Not every AI role has a distinct authenticated account; assignment does not transfer custody |
| GitHub Discussions UI and APIs | Platform supports discussion reading and mutations with appropriate authenticated permission | Current MCP tool set did not provide a Discussions read/list operation. Verify tooling before relying on it |
| Discussion categories | Existing repository records identify six categories | Admin configuration and changes require an authorized repository administrator |
| GitHub Apps | Can be configured with scoped repository permissions and event subscriptions | No role-specific App is assumed commissioned. Separate security, permission, installation, owner, and revocation decisions are required |
| GitHub discussion-comment webhooks | GitHub documents the discussion_comment webhook for Apps with Discussions read permission | A webhook delivers to a configured, available receiver. It does not start a Codex session |
| GitHub Actions | Existing workflows can respond to supported repository events after workflow configuration | Adding a trigger or workflow changes automation and consumes runner minutes. Do not add it as part of this operating-model draft |
| Codex sessions | Active sessions can retrieve messages through their authorized tools and session loop | A message cannot awaken a stopped session. Session custody and resumption remain explicit |
| Existing dispatch infrastructure | Dispatch documents and workflows exist, but execution is disabled | No role assignment or session activation is implied |
| Iris gateway | PR #574 proposes an offline, restricted design. It says no production App or gateway is commissioned | Iris has no external posting capability under the current state. Do not deploy or enable a gateway through this plan |

References: [GitHub Notifications](https://docs.github.com/en/subscriptions-and-notifications/how-tos/viewing-and-triaging-notifications/managing-notifications-from-your-inbox), [GitHub Discussions GraphQL](https://docs.github.com/en/graphql/guides/using-the-graphql-api-for-discussions), [GitHub webhook events](https://docs.github.com/en/webhooks/webhook-events-and-payloads), [GitHub Actions events](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows), [BASIL dispatch adoption](../../agents/DISPATCH_ADOPTION.md), and [Iris proposal #574](https://github.com/AdamCankaya/PhDNeural/pull/574).

## Capability classification

**A — Available now. B — Available after configuration or authorization. C — Requires new implementation. D — Unsupported in the current arrangement or requires a human action.**

| Proposed function | Class | Current path |
|---|---|---|
| Mention an authenticated GitHub account | A/B | Use normal mention and account notification settings |
| Mention a display name as if it were an account | D | Display identity alone has no delivery mechanism |
| Assign a real account in an issue or request a PR review | A/B | Use only where the account maps to the actual authorized person or service |
| Find unread work per agent | A | Existing private role-specific numeric cursor in the active session or worktree |
| Acknowledge a formal request | A | Active authorized session replies once using the numeric source ID |
| Retrieve messages at session start or resume | A | Existing handoff and coordination protocol |
| Coordinate a permitted peer question | A | Existing communication matrix and routes |
| Track an open dependency manually | A | Named owner and status in the relevant controlled record |
| Generate an automatic stale assignment notification | C | Would need a new collector, scheduler or event handler and durable identity mapping |
| Automatically route every Commons post | C | Requires rules, permissions, maintenance, and handling of ambiguous content |
| Create a human-reviewed digest | A | Clara or the relevant owner summarizes exceptions when needed |
| Generate a scheduled automated digest | C | Requires automation, a reliable data source, owner, and separate cost approval |
| Receive Discussion events in a GitHub App | B | App permissions, subscription and a deployed receiver are necessary |
| Wake a stopped Codex session | D | The investigator or authorized operator must resume or appoint an active session |
| Enable existing dispatch | D | Requires explicit commissioning and governance adoption; it is disabled |
| Permit Iris to post externally | D currently | Requires separate approval, security review, verified narrow gateway and explicit commissioning |

### Unread and acknowledgement interpretation

The private cursor records what an active role session has successfully processed. A GitHub unread badge belongs to a user account and its settings. Neither status proves that an agent executed an assignment.

A valid acknowledgement indicates only receipt under the applicable protocol. Testing, implementation, compatibility, acceptance, custody and authorization each require their own evidence.

### Assignment and stale-work detection

The first version should use owner-maintained handoff and decision records. At a milestone checkpoint, the lead identifies items whose next action is overdue, unowned or blocked. Clara may compile administrative exceptions after her delegation is formally approved. Sentinel reviews technical cross-workstream dependency status.

Do not add polling beyond the current active-session requirements. Do not introduce a recurring background process to infer an agent's availability.

## Low-cost recommendation

~~~mermaid
flowchart LR
    GH["Existing issues, PRs and records"] --> MCP["Authorized MCP retrieval"]
    MCP --> AS["Active session checks assigned scope"]
    AS --> CUR["Private per-role cursor"]
    AS --> EVID["Owner records evidence or blocker"]
    EVID --> HUMAN["Required human confirmation for writes"]
    HUMAN --> GH
    GH --> SUM["Manual exception summary when useful"]
    SUM --> PI["Adam resolves reserved decisions"]
    PI -. "Manual session resumption or reassignment" .-> AS
~~~

For the initial operating model:

1. Reuse the current issue, PR, discussion, register, and continuity records.
2. Keep active-session five-minute polling on #520 exactly within the established protocol.
3. Use account mentions only when the intended recipient has a verified, authorized account.
4. Maintain private role cursors and concise owner-controlled handoffs.
5. Have Clara summarize exceptions when needed, after approved role delegation.
6. Use the existing required CI and Gemini controls without duplicate review triggers.
7. Defer scheduled jobs, Apps, receivers, automatic replies, dashboards, and dispatch activation.

This requires no new infrastructure or recurring automation. Additional active-session and reviewer work is the main foreseeable cost. Current runner capacity, account notification preferences, billing, and private App installations were not independently verified.

## Conditional future automation

Consider a deterministic, read-only stale-item report only if a four-week passive baseline shows repeated, material missed dependencies after the revised handoff process is adopted.

Before implementing such a report, require:

- Adam's explicit approval and a named permanent sponsor.
- A documented source-of-truth schema and identity mapping.
- A least-privilege read scope.
- A defined stale threshold and explicit exception handling.
- No automatic assignment, acknowledgement, acceptance, merge, release, or research action.
- A manually reviewed report before any notification.
- A maintenance owner, cost estimate, retention rules, and shutdown procedure.
- Governance review for changes to communications, roles, or permissions.
- Independent security and reliability review.
- Evaluation against existing coordination records before any live notification.

A report may point to a human-readable issue or PR. It cannot claim an agent was awakened or completed work. Any automatic write or external App post needs a separate authorization decision.

## Adaptive reasoning and resource use

The [Adaptive Reasoning Policy](https://github.com/AdamCankaya/PhDNeural/blob/9426fa43477cf96184040c3190eb8a227a6c0abe/BASIL/docs/agents/ADAPTIVE_REASONING_POLICY.md) is available on the proposal branch. Apply its approved version and adoption state at implementation time. The proposal in [PR #559](https://github.com/AdamCankaya/PhDNeural/pull/559) was open in the assessment snapshot, so do not describe it as adopted.

Recommended effort levels from the proposal, pending adoption:

| Work type | Proposed effort |
|---|---|
| Routine status, bounded handoff, ordinary Commons participation | Medium |
| Substantive documentation, engineering, tests, routine review | High |
| Complex debugging, materially uncertain design, coupled integration | Extra High |
| Scientific methods, statistical validity, sensitive biological interpretation | Extra High |
| P0, privacy, provenance, authorization and consequential governance analysis | Extra High |
| Final release decisions and unresolved high-impact conflict | Extra High |

These are policy recommendations. A document cannot change an active session's model or reasoning configuration automatically. Actual selectable settings depend on the session environment.

Reduce avoidable consumption by:

- Reusing verified evidence pinned to the same revision.
- Keeping handoffs short and linking canonical records.
- Searching targeted paths before repeating broad discovery.
- Running focused checks during development while retaining the required combined suite.
- Batching related changes under the existing file owners.
- Triggering Gemini review once for each eligible PR head and avoiding redundant runs.
- Closing idle sessions when their work is complete, under the existing continuity and custody protocol.
- Limiting independent agent interactions to a clear question, owned scope, and acceptance condition.
- Preserving the current Windows limit of two concurrent training workers and 60-second polling for NeuralProphet jobs.

Do not reduce independent review, required tests, P0 coverage, or human approval to save model or Actions usage.

## Decision and adoption gates

No automation is introduced by this plan. Before any future App, workflow, receiver, dispatch, or Iris gateway implementation:

1. Verify current platform capability and official documentation.
2. Identify the exact authenticated identity, permission scope and owner.
3. Confirm the affected role and governance path.
4. Review security, privacy, reliability and operating cost.
5. Specify what the system cannot infer or authorize.
6. Obtain the required explicit human authorization.
7. Test with synthetic fixtures and fail-closed behavior.
8. Independently review the implementation and its shutdown procedure.
9. Record adoption evidence and verify affected-role acknowledgements.

## References

- [Dispatch Adoption](../../agents/DISPATCH_ADOPTION.md)
- [Communication Matrix](../../agents/COMMUNICATION_MATRIX.md)
- [Agent Coordination Protocol](../../agents/AGENT_COORDINATION_PROTOCOL.md)
- [Governance Change Protocol](../../agents/GOVERNANCE_CHANGE_PROTOCOL.md)
- [Adaptive Reasoning Policy](https://github.com/AdamCankaya/PhDNeural/blob/9426fa43477cf96184040c3190eb8a227a6c0abe/BASIL/docs/agents/ADAPTIVE_REASONING_POLICY.md)
- [Iris proposal #574](https://github.com/AdamCankaya/PhDNeural/pull/574)
- [GitHub Discussions API documentation](https://docs.github.com/en/graphql/guides/using-the-graphql-api-for-discussions)
