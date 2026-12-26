# BASIL dispatch commissioning record

**Status: PHASE 0 ONLY.** This record describes gates and owner actions. It does not enable execution. The canonical deployment file is `../../../scripts/agent_dispatch/deployment.json`. Its current phase is zero, governance receipts are disabled, evidence and principals are empty, and writers is empty. Treat missing evidence or accounting as a stop.

## Authority and baseline

Sentinel owns the dispatcher and technical incident response. Clara supports governance evidence and takes over adoption tracking only after effective transfer. Sentinel retains incumbent distribution duties until then. Role owners retain custody of their sessions and work. Adam authorizes spending, privileged identities and deployment phases. No check, receipt, session idle state or elapsed time grants custody or research authority.

PR #536 established the bounded dispatcher. PR #575 adds signed governance receipts and remains a separate review/merge dependency. PRs #582–#585 established or proposed operating-model and transition records. They do not commission execution. Reconcile live status and adopted revisions before every phase.

## Capability readiness

| Capability | Current disposition |
|---|---|
| Request schema, template and role policy | Implemented in #536; offline verification required on current main |
| Principal identity, signing and authenticated request | Implemented as a contract; production principals and keys unconfigured |
| Custody, lease, stale state and duplicate/replay denial | Implemented in ledger; private ledger and eligible writers absent |
| Budgets and execution limits | Policy controls exist; real accounting and approved ceilings absent |
| Fresh bounded read-only execution | Workflow path exists; disabled, not live verified |
| Draft writing | Narrow generated patch path exists; no writer commissioned |
| Receipt acknowledgement | #575 pending; keep receipt-only distinct from execution |
| Continuation and return routing | Code path exists; end-to-end role round trip unproven |
| Existing IDE conversation wake-up | No supported mechanism established by this infrastructure |

Do not label a role eligible without an accepted registry entry, authorized principal mapping, current charter and continuity, current base revision, explicit task template and verified custody release. Iris (08) remains advisory/read-only and is ineligible for dispatch writing or execution.

## Five deployment phases

### Phase 1 — offline

On a reviewed checkout, run the documented dispatch checks and synthetic demo, full project tests, compile checks and independent engineering/security/governance audits. Save commit, commands, result summaries and reviewer findings. The demo uses temporary fabricated roles and a local temporary repository. It proves no model call or live custody transition.

### Phase 2 — GitHub dry run

First verify the dry-run workflow revision is on main and Phase 1 evidence applies to it. Obtain the investigator’s run confirmation required by AGENTS.md. Run only `operation=dry-run` on standard GitHub-hosted Ubuntu. Verify the run did not execute admission, issue identity tokens, access model credentials, alter ledger state, publish, continue or create a PR. Record run URL, SHA and jobs. A job start alone is not a passed phase.

### Phase 3 — read-only pilot

Requires independent phase 1/2 acceptance and explicit investigator approval of a single requester, receiver, task template, verified numeric identity/signing arrangement, released custody, private ledger, federation, runner/environment, one invocation and cost ceiling. Begin with fabricated synthetic input. No API spend is authorized at the present $0 budget. Prove request through verified result, lease release, no duplicates and emergency suspension before considering completion.

### Phase 4 — draft writer

Requires successful Phase 3 and a separate investigator authorization naming writer, branch, base SHA, exact fabricated paths and publication method. Isolate a task branch, verify allowlisted output and CI, and produce a draft PR only. No active research PR is a test target.

### Phase 5 — continuation

Requires successful Phase 4 and separate investigator approval. Demonstrate Sentinel 04 → Max 03 → Sentinel 04 on synthetic content. Record authentication, requester release, receiving custody, duplicate and replay denial, returned result, independent verification, interruption recovery, lease transitions and actual cost. Until successful, automatic reactivation and agent-to-agent continuation remain unproven.

## Owner setup checklist

1. **Repository administration:** On main, reconcile #535 and agent registration/continuity. Protect dispatcher, registry, workflow and environment with existing branch rules and independent review. Keep standard GitHub-hosted Ubuntu runners. Do not alter the TSA Hetzner runners.
2. **Identity:** Securely map distinct numeric actors and signing-key references to roles. Do not use one personal GitHub account as proof of seven independent principals. Verify approved repositories, branches, paths, templates and role authority. Keep private keys outside GitHub content and model jobs.
3. **Private state:** Before any live request, the administrator must configure and independently test the isolated ledger repository/environment, authentication, retention and recovery. The current deployment lists no principals, released writers or ledger evidence.
4. **Workload identity and model:** Verify the approved Codex Action revision, OIDC trust subject, repository and environment restrictions, token permissions and data boundary. Do not pass interactive subscription credentials or login tokens to Actions. Subscription CLI availability does not prove Actions authentication or account entitlement. With the present $0 API budget, paid model execution remains disabled.
5. **Runner and isolation:** Retain public-repository GitHub-hosted Ubuntu for dry runs. Phase 3 needs proof of no alternate credentials, patient data, untrusted-code execution or unrestricted network/write access. Do not provision a new service or use TSA runners.
6. **Role admission:** Process each role separately. Require current registration, owner-held custody, signed release, authorized branch/base, narrow template, independent review and recovery evidence. Automatic activation never supersedes a live incumbent.
7. **Budget:** Keep zero API allowance until Adam approves a concrete ceiling through the secure billing/configuration path. At $0, live model phase 3 cannot start. Configure fail-closed request, role, daily/monthly, runtime, concurrency and invocation limits only after accounting is verifiable. Cost estimates and subscription alternatives are in [SUBSCRIPTION.md](SUBSCRIPTION.md).
8. **Pilot approval:** After all preceding evidence is reviewed, ask Adam once for the exact requester, receiver, template, SHA, environment, cost ceiling and emergency-stop test. Do not advance a phase on general strategic approval.

## Dispatch status and response

Use the private ledger as operational source of truth. Public reports may expose only request ID, phase, sanitized run link, approved revision and terminal outcome. State meanings: recorded; awaiting eligibility; awaiting custody release; awaiting approval; ready; running; awaiting verification; completed; blocked; failed; suspended; released. Never disclose signatures, token material, prompts, private paths or ledger records.

## Emergency stop and rollback

1. Disable admission and freeze new ledger requests.
2. Cancel queued and running workflow jobs. A variable change alone does not stop a running job.
3. Revoke affected environment authorization and compromised credentials using the approved secure administrator interface.
4. Preserve ledger, run, lease and audit evidence. Do not clear ambiguous leases automatically.
5. Reconcile incomplete request, budget reservation, publication and custody states with an independent reviewer.
6. Return deployment to disabled phase zero and verify no active jobs or writer releases remain.
7. Restore only after independent incident review and new explicit phase approval.

For a phase rollback, disable new admission first, stop in-flight jobs, retain evidence and verify the state ledger before reverting configuration. Do not delete workspaces or rewrite shared history.

## Current limits

No authenticated principals, private ledger, approved cost ceiling, eligible released receiver or demonstrated subscription-authenticated hosted model path is established here. No live phase is commissioned. Exact Codex IDE session wake-up is unproven. Offline code and GitHub dry-run can be completed without paid execution; a fresh subscription-based local role execution still needs a supported, custody-safe activation path and cannot be inferred from repository workflow support.


See [subscription options, pilot evidence and cost limits](SUBSCRIPTION.md).
