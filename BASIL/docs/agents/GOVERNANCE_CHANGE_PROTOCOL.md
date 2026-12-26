# Governance change protocol

## Authority and scope

Until the gated G2 transfer defined below becomes effective, Agent 04 remains accountable for this process and its adoption evidence. After the exact approved effective revision and recorded UTC cutover, Agent 07 (Clara) becomes the sole recurring administrative coordinator for governance distribution, applicability, acknowledgement tracking, adoption evidence, blocker follow-up, reporting and investigator decision coordination. Agent 04 retains shared technical integration, consistency checks and independent technical verification within its charter. The investigator remains the source of project approval. A proposal, draft, merge status, comment, automated test or agent acknowledgement does not silently approve a governance change. Record an explicit investigator directive separately when it takes effect before its documentation PR lands, with scope and effective date.

Apply this protocol to changes affecting project instructions, permanent roles, ownership, coordination, handoffs, recovery, dispatch, privacy, P0, authorization, validation, CI, workstreams or approved operating procedures. Skip formal cycles for ordinary progress, handoff refreshes, acknowledgement entries and historical corrections. Record simple editorial changes as G0 if useful.

The authoritative revision is the reviewed, merged revision on the approved target branch, or an explicitly recorded investigator directive. Identify it by full commit SHA. Preserve the preceding revision and explain supersession.

## Classification and response

| Class | Scope | Response |
|---|---|---|
| G0 Informational | Editorial correction or clarification without changed behavior | Log and distribute to affected roles. Acknowledgement is generally unnecessary. |
| G1 Operational | Procedures, routine workflow, communication, recovery or a limited role update | Notify affected roles. Request acknowledgement and verify applicable changes. |
| G2 Material | Ownership, interfaces, dispatch eligibility, methodology, acceptance or several roles | Require impact assessment, acknowledgement, implementation evidence and independent verification. |
| G3 Critical | Patient privacy, P0 isolation, institutional constraints, authorization, scientific validity or emergency restriction | Communicate immediately to every affected role. Apply the restriction at once. Suspend affected activity if compliance is uncertain and escalate to the investigator. Continue unrelated authorized work. |

A G3 safety restriction applies while the complete record is assembled. That does not adopt unrelated parts of a draft.

## Change lifecycle

1. Verify authority, source and merged or directive revision. Inspect concurrent work and identify affected paths and roles.
2. Assign the next unique `GOV-YYYY-NNN` identifier. Classify impact and document the rationale, previous and new version, affected roles, required actions, evidence, dependencies and superseded requirements.
3. Add the versioned record and agent-by-agent rows to the governance changelog and adoption register. Keep historical rows.
4. Publish one sanitized project-wide request in the approved governance channel or governance PR. For BRCA-preview matters publish the relevant cross-reference on #520 within its scope. Use numeric reply IDs. Check all comment pages first and avoid duplicates.
5. Request each affected role to review the authoritative files, its charter and dependencies, and report receipt, implementation or a blocker using the acknowledgement template. An inactive role remains pending.
6. Until cutover, Agent 04 serializes shared governance. After cutover, Agent 07 coordinates administrative distribution and adoption. The authorized shared-file editor coordinates amendments with each incumbent owner. Each role updates only its own exclusive charter and continuity records. Preserve custody and unpublished work.
7. Independently verify each claimed implementation against the authoritative revision and recorded acceptance evidence. An agent's own assertion cannot certify its material governance work. Obtain qualified scientific or institutional decisions from their designated authorities.
8. Update the register with dated evidence and disposition. Publish one concise completion or blocker report. Keep open dependencies and incomplete roles visible.

## Acknowledgement and adoption states

Use `NOTIFIED`, `RECEIVED`, `REVIEWED`, `IMPLEMENTATION_REQUIRED`, `IMPLEMENTED`, `VERIFICATION_PENDING`, `VERIFIED`, `BLOCKED`, `NOT_APPLICABLE` or `SUPERSEDED`.

An acknowledgement records receipt or understanding exactly as stated. `REVIEWED` requires the full authoritative revision and relevant role files. `IMPLEMENTED` needs owner evidence. `VERIFIED` requires independent evidence. `NOT_APPLICABLE` requires a recorded scope justification. A change is complete only when all required roles and evidence meet its acceptance criteria. Preserve the distinction between implementation completion, scientific judgement, institutional permission and authorization for a particular research action.

## Automated detection and dispatch

Run offline consistency checks on the registry, titles, role files, ownership declarations, required references, P0 wording, acknowledgement evidence and revision freshness. Use the repository's `validate_governance.py --root .` after implementation. Findings are review prompts. A passing validator cannot grant authority or establish scientific compliance. The optional strict mode is suitable only when a proposed release needs all required evidence. Open, honestly recorded adoption rows must not fail routine contributor work.

Dispatch is allowed only under a separately approved, operational deployment with verified principals, writer custody, budgets and safeguards. The current Agent Dispatch deployment is disabled at phase zero. Never start a model call because a change was detected. If eligible dispatch later exists, create a bounded read-only review request first, then request scoped implementation only after custody is confirmed. Preserve the assigned role and branch; dispatch cannot take over an unreleased workspace.

Avoid recursion. Agent adoption, handoff, ACK, register and report updates are evidence for the existing governance change and must not start another cycle. Only a separate substantive approved requirement creates a new ID. Deduplicate by change ID, authoritative SHA and message reference. Do not automatically reply to an acknowledgement or notification. Enforce chain-depth, retry, daily-use and emergency stop limits in dispatch controls.

## Startup, replacement and recovery

Every permanent or replacement role reads AGENTS.md, the registry, current governance files, its ROLE, HANDOFF and DECISIONS, recovery instructions and the latest register. Compare the full authoritative SHA with its last reviewed revision. Check pending assignments, branch identity and writer custody. Continue compatible work, process applicable requests and update the handoff. If records disagree or ownership is unknown, stop affected writes and report the discrepancy. Conversation history is supplementary evidence only.

## Emergency and escalation

Agent 04 or an authorized investigator may record an immediate hold on the affected activity when a G3 restriction is implicated. Following cutover, Agent 07 coordinates notification and records. Notify affected agents with the revision, hazard scope and safe next action. Preserve logs and evidence needed for review, without patient or secret data. Escalate unresolved authority, institutional or clinical questions to the investigator and the appropriate qualified reviewer. Resume held activity only when required evidence and authority are documented. Never weaken P0 or the research gate to clear an adoption status.

## Operating boundaries

Preserve all five P0 conditions and the authoritative 18-item register. No adoption grants data access, partitioning, research training, test-set access, clinical or institutional approval, publication or release. Agent 07 coordinates governance but cannot manufacture approval, authorize research or certify its own material implementation. Agent 07 has no #520 sender authority from registration alone. Agent 04 retains its technical integration and assurance scope and cannot self-certify its own material controls.

## Reproduce the checks

Use the project interpreter from the checkout root with full Git history. On Windows use .venv\Scripts\python.exe. On Linux use .venv/bin/python.

```text
<interpreter> -I BASIL/scripts/validate_governance.py --root .
<interpreter> -I BASIL/scripts/validate_governance.py --root . --base <trusted-full-sha>
<interpreter> -I BASIL/scripts/validate_governance.py --root . --strict
<interpreter> -I BASIL/scripts/check_governance_tests.py
```

The working evidence source is [governance_adoption.json](governance_adoption.json). Before cutover update it in the 04 shared branch. At cutover document a single authorized ledger writer and branch for 07 under the approved custody agreement. Retain 04 for technical integration. Retain historical receipts in Git and the [changelog](GOVERNANCE_CHANGELOG.md). After reviewing the evidence, regenerate the [register](GOVERNANCE_ADOPTION_REGISTER.md) with `--render` and rerun without it. The revision is the landed SHA. For an explicit early directive it is the then-current reviewed operating baseline. Clearly identify the separate directive, effective scope, source and later implementation in the history. Check direct authority with the investigator. Never infer approval from the URL field.

Use one row per affected role. The per-change matrix distinguishes roles outside scope from an affected owner claiming NOT_APPLICABLE, which requires a written reason. To supersede a rule, append a new change naming the earlier ID in supersedes and mark the earlier change SUPERSEDED. Retain both histories. The command line performs no publishing or dispatch. Keep the stable task key (change ID, revision, agent) in durable dispatch state if authorized in future. Advice to request a review never acquires a lease.

The read-only [workflow](../../../.github/workflows/basil-governance.yml) checks pull requests, merge groups, main pushes and explicit dry runs. It reads repository content only, does not subscribe to comments and has no issue, dispatch, model, identity or write permissions. Check the PR diff with a trusted reviewer before relying on modified policy or workflow code. CI checks schema, consistency, Git history, role drift and fabricated regressions. It fails on contradictions. Honest gaps and paths that need human impact classification remain visible. Use strict mode for closeout. Pending paths need review even if editorial. Absence of drift does not prove identity, remote evidence authenticity, clinical correctness or human approval.

At resumption and during active sessions inspect #520 and relevant governance PRs on the existing five-minute cadence. Check external controls, approvals, branch rules, private restrictions and issue amendments through authorized channels. Git diffs cannot detect changes outside the checkout. No detached local worker, auto-commenter or paid invocation is installed.

### Independent authority review

The ledger's approval URL is a reported reference only. An independent reviewer verifies the actual investigator instruction, identity, scope, effective date and exact revision outside the validator. Record a registered verifying peer’s two-digit ID (different from the owner, and different from 04 for the authority review), matching revision and GitHub pull request review URL in `authority_review` on the open record before final closeout. The reviewed base must already contain that receipt and final role evidence when marking COMPLETE. URL shape and Git history checks cannot verify the author or content of a human review. Do not self-certify. This check on final reporting never delays an immediate restriction or requires a G0 agent acknowledgement.

### Trusted review evidence

Keep ordinary comments as supporting evidence while verification is pending. For VERIFIED or an authority review, a designated independent maintainer first checks the GitHub PR review author against the assigned peer, the exact reviewed subject and scope, and any investigator directive. Preserve that check in a separately reviewed base commit in `BASIL/docs/agents/review_receipts.json`. The file is an array of objects with change (GOV ID), owner (two digits or authority), reviewer (peer ID), revision (governance SHA), subject (implementation commit URL or directive URL), and receipt (exact GitHub PR review permalink). Require one exact match. A same-PR declaration, unauthenticated comment or missing record cannot close verification. No receipt is seeded by this proposal. Ensure independent review and protected base custody before relying on these records. The offline check cannot authenticate a human. A technical review of a role PR remains valid within its original scope.


## Gated transfer of recurring administration

The transfer is G2. Until every gate is evidenced in the authoritative governance PR and register, Agent 04 remains the single accountable administrative owner. Preparation, review, merge, acknowledgement or a proposed date alone does not cut over.

Cutover requires: (1) the exact investigator-authorized and independently reviewed revision; (2) reconciled inventory of open requests, unacknowledged changes, receipts, blockers, decisions, permissions and authoritative records; (3) Agent 04's explicit revision-bound handover; (4) Agent 07's explicit numeric receiving acknowledgement; (5) implementation evidence from affected owners; (6) qualified independent verification by a non-owner, with conflicts recorded; and (7) an exact effective UTC date recorded by the authorized governance editor. Agent 07 cannot verify its own implementation. If any item is absent or disputed, retain the prior accountability.

At cutover Agent 07 assumes the recurring administrative process with no dual ownership. Agent 04 retains technical integration and the independent technical checks required by its charter. Rollback requires a versioned, human-authorized governance change, an exact prior safe revision, explicit reassignment and receipt, independent verification, and a recorded effective time. Preserve history and suspend only affected transfers while resolving a gap.

## Applicability and advisor record

The seven operational role IDs remain the machine-readable operational registry unless its schema and authority are separately amended. Assess applicable governance duties for 01–07 in their role rows. Record Iris (08) in a separately identified advisory applicability record with delivered, acknowledged, implemented, independently verified, blocked and not applicable states. Her advisory obligations and permissions restrictions are separate fields. Where no authorized live route exists, acknowledgement remains blocked or pending and uses the approved investigator-mediated process. Never count an invitation, appearance or delivery as adoption.

## Recording the change of coordinator

**Current assignment on this candidate is 04.** The candidate deliberately has no active receipt or approved digest. No live ledger row or charter changes here. Activation is a separate, supervised decision. A comment, role title, proposed date or digest alone grants no authority.

1. On the dedicated governance PR, 04 supplies a revision-bound inventory of all open requests, historical replies, evidence, decision queue, exceptions, approved channels, access limits, blockers and last safe revision. Identify the exact responsibilities released, excluded technical duties and unresolved obligations. 07 independently reconciles the list and gives an explicit numeric receiving response or lists discrepancies. Preserve prior responsibilities until all conditions pass.
2. Have Adam designate a qualified, uninvolved verifying peer. Check actual identities, conflicts, authority, relevant commits and six distinct evidence references. Require trusted base review receipts under the existing procedure. The reviewer must be outside 04 and 07. Comments alone never replace formal PR review. Any missing evidence, unresolved conflict or stale scope holds the transfer. No credentials or private evidence in Git.
3. Separate the coordinator G2 from later eight-agent adoption. Record the handover evidence on the reviewed base before closeout. In the cutover revision complete the G2 with both outgoing and incoming roles independently VERIFIED, supersede the prior assignment (initially GOV-2026-002), preserve historical records and regenerate the register. Use the independently reviewed governance subject SHA for the ledger revision. The effective UTC time is the authorized handover time and must have arrived. The change cannot take effect before the approved cutover lands.
4. In that same reviewed change, set both responsible and coordinator cells in both governance rows, add the receipt described below and pin its SHA-256 in BASIL/scripts/governance_transfer.py. Set TRUSTED_REVIEW_BASE in that module to the independently reviewed ancestor commit containing the verified review_receipts.json entries. The governance subject must be an ancestor of that base. Both validators require the exact matching reviews. Compute the digest on UTF-8 file bytes with CRLF converted to LF. Require review of the digest and the exact final PR head. No environment override, fallback owner or clock-triggered dispatch exists.
5. Run continuity, the governance test suite and the governance validator against the trusted full base commit. Review all pending obligations and new drift manually. Recheck the merged revision, owner charters, investigator instructions and custody before 07 acts. Route substantial governance replies to the authoritative PR. Keep 04 on technical oversight and shared integration. No new sender on #520.

### Receipt schema

The file BASIL/docs/agents/governance_transfer.json is one JSON object. Use these exact fields only.

| Fields | Required meaning |
|---|---|
| change_id, revision | G2 ID and full lowercase 40-character approved subject SHA matching the ledger |
| previous_owner, owner | Two-digit strings for the single outgoing and incoming owners. Only 04 to 07 or an explicit 07 to 04 reversal |
| effective_utc | UTC timestamp in YYYY-MM-DDTHH:MM:SSZ format, with the same calendar date as the ledger |
| release, receipt, approval | Distinct positive numeric GitHub comment IDs matching the outgoing and incoming ledger acknowledgements and investigator directive |
| inventory, implementation, verification | Three more distinct positive numeric comment IDs indexing the reconciled inventory, implementation evidence and independent assessment. Inspect the linked evidence directly |
| verifier, non_producer | Two-digit independent registered peer ID matching the authority review, plus JSON true. Eligibility and independence require human confirmation |

The offline validator checks structure, chronology and recorded references. It cannot authenticate people or determine whether a message proves the stated facts. Do not put a draft receipt at the active path. Keep 08 in the restricted applicability annex. Do not close the separate adoption program on the strength of this transfer.

### Rollback after cutover

Suspend affected administration on a material discrepancy and escalate to Adam. Retain the last recorded owner until authorized reversal. Require a later G2 superseding the active change, 07 release, 04 receipt, fresh review and human approval, a later effective UTC, and updated ledger, receipt, digest and both rows together. Never delete a receipt, replay an old one or use a previous date to revert accountability. Keep recovery evidence in version history.
