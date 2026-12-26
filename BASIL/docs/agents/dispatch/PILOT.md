# Disabled commissioning proposal

**Status:** proposed, disabled, and uncommissioned. This document is an approval packet. It changes no repository, GitHub, OpenAI, identity, ledger, environment, permission, budget, or research setting. Review and approve the exact implementation revision before any external setup. Paid execution remains disabled.

## Verified baseline

- Reviewed code baseline: `9192b9cb571208dc140bb281dd6c20b14cfcdadc`.
- [GitHub-hosted dry run](https://github.com/AdamCankaya/PhDNeural/actions/runs/51279889822) passed 34 credential-free tests at that baseline. Admission, OIDC, model execution, ledger, publication, and continuation were skipped. This establishes a dry-run result only.
- Deployment stays at phase 0 with no principals, writers or eligible roles. Private ledger availability and protection are unverified. Use the draft PR for the candidate SHA, exact checks and independent reviews.
- Model work remains out of scope. Raw Windows recovery inputs for 03 and 04 exceeded the 64,000-byte context limit in rehearsal. No truncation or budget increase is approved.

## Receipt-only operation

Use the [v1 payload schema](../../../scripts/agent_dispatch/governance.schema.json) inside the existing signed request envelope. Both variants bind a numeric main-merged source PR, its merge SHA, the reviewed open governance ID, role and notice comment on that PR. The signed checkout SHA separately pins current main. A unique NOTIFIED row with that comment and no ACK must exist in the [adoption record](../governance_adoption.json). A proposed register entry on a draft PR is insufficient. Older free-form notices need manual review.

1. Only 04 may index a notice for a different, explicitly released role with a recorded local release. A governance-delivery outcome of NOTICE_INDEXED proves only that the notice was located. It never wakes a session.
2. A governance-receipt needs a matching owner, actor and canonical v4 session UUID, renewed within 900 seconds. Its numeric reply must be that actor’s own formal comment on the same PR. Required lines are the exact header below and unique GOVERNANCE_ID, AGENT_ID, AUTHORITATIVE_REVISION and STATUS fields. The example uses fabricated identifiers.

~~~text
[BASIL-CONTINUITY] AGENT=03 TYPE=ACK REPLY_TO=123
GOVERNANCE_ID=GOV-2026-999
AGENT_ID=03
AUTHORITATIVE_REVISION=aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
STATUS=RECEIVED
~~~

For an obstacle use TYPE=BLOCKER and STATUS=BLOCKED together. Preserve the substantive evidence required by the [governance protocol](../GOVERNANCE_CHANGE_PROTOCOL.md). No inference from silence, actor names or shared accounts. The ledger records one observation per kind, role and change. Inspect the original comment again before any manual adoption update. Main is checked before and after the ledger write. A cross-repository write cannot be atomic with main. A stale or failed post-write check blocks the run and may leave a pinned historical observation. Require a successful run and current revision before manual use. Quarantine a mismatched observation, preserve it, and reconcile independently before retry. Changed, withdrawn or superseded evidence also needs independent reconciliation. No automatic approval, reply generation, public post, activation or callback.

## Configuration for review only

Keep [deployment](../../../scripts/agent_dispatch/deployment.json) disabled. After authorization only, a separate reviewed deployment would require phase and maximum_phase 3, governance_receipts true, empty writers, evidence links for phases 1 and 2, and unique numeric actor IDs and SSH Ed25519 public keys for 04 and one consenting pilot role (proposed 03). Require a separate role-local signer and dedicated actor per role, plus reviewed registry eligibility. Do not enroll on a shared login. Never send private keys. An SSH-signed ownership claim, renewal or release remains separate from acknowledging a notice. Inventory every local workspace and preserve unpublished work before release.

Use only a protected main-only basil-dispatch-state environment, reviewed SHA and job, with investigator review and no bypass. Restrict BASIL_LEDGER_TOKEN to the separate private ledger contents. Existing code expects a token. Prefer a future short-lived GitHub App token via an independently reviewed identity broker if available. OIDC alone does not supply the repository token. No model credentials, model environment, publication environment or provider spend. Never enable until a trusted workflow boundary is proven. Deny phase outside 3, all downstream stages, ordinary requests, retry, resume and reconciliation in this mode.

Proposed BASIL_DISPATCH_LIMITS for a single two-role exercise, one notice and one receipt in a rolling day. Limits count successful ledger observations and existing execution attempts. Failed admission and ownership operations still consume runner time. Require external Actions budget controls and manual environment approval for each trial. Cancel on the first failure.

~~~json
{"concurrent":1,"minutes":5,"retries":0,"depth":1,"daily":2,"repeats":1,"failures":1,"units":2,"context_bytes":64000,"result_bytes":12000}
~~~

## Dependencies and security evidence

1. Finish code and negative tests on an isolated branch. Verify receipt mode rejects request, resume, retry, continuation, callbacks, writer publication, unregistered actors, wrong role, stale/mismatched local ownership, duplicate request IDs, incompatible revisions, unapproved or superseded governance notices, and any research execution. Run the full applicable test suite, compile checks, offline validator, CI and two independent read-only audits against the same exact revision.
2. Use existing approved workflow definitions and least-privilege permissions. Do not modify workflow authorization, repository rules, secrets, or protections as part of this proposal. Workflow changes require their separate approval under `AGENTS.md`.
3. Before receipt operation, an investigator-controlled private ledger must exist with a reviewed schema, generation-zero disabled state, independent access review, protected history, audited backup/recovery, emergency disable procedure and no hosted Actions. Repository `GITHUB_TOKEN` recursion behavior must not be treated as a trigger mechanism. Duplicate and replay denial must be demonstrated against the actual ledger implementation.
4. Establish distinct, authenticated agent principals, role mapping, signed request and receipt verification, and explicit session ownership/release evidence. GitHub account text, session timeout, silence, notification delivery, prior ACK, or an idle IDE cannot release a writer. A receiving agent must respond in its own authorized session. Ambiguous or unpublished custody blocks operation.
5. Confirm no model or protected-data credentials are available to receipt workflows. Restrict ledger access to the state operation. Preserve research isolation, all five P0 conditions, and all research execution denials. No patient data or private research artifacts may enter the runner or ledger.
6. Retest offline and through the approved hosted dry-run path on the exact candidate commit. Record immutable source/workflow hashes, environment versions, test counts, no-skips evidence, workflow links and the independent findings. Do not elevate the phase based on dry-run success.

## Consolidated future approval request

Only after the dependencies above are satisfied, present one approval packet naming the exact commit and change, requested receipt-only operation, roles and individually verified principals, custody evidence, ledger and workflow revisions, test and audit links, limits, rollback, and responsible operators. Ask the investigator to authorize the exact external configuration actions, if any. Obtain separate approvals required for repository administration or workflow changes. Do not request approval for model execution, live agent dispatch, code writing, automatic continuation, paid usage, research-data access, research training, holdout access, scientific decisions, or publication as part of the receipt-only stage.

No acknowledgement is to be fabricated. Missing agent replies stay pending and require normal-session follow-up. Receipt status is not adoption verification.

## Emergency disable and recovery

The emergency owner must be able to set BASIL_DISPATCH_ENABLED to false, cancel queued/in-flight runs, set the ledger disabled flag, revoke its restricted credentials, stop new workflow admission and preserve the ledger for audit. Verify the documented sequence before commissioning. On incident or uncertain custody, stop affected writes and admission, preserve run IDs and safe metadata, notify the investigator, and reconcile ownership before resumption. Restore only from a reviewed backup after independent integrity verification. Do not delete a worktree, ledger history or recovery evidence as part of rollback.

## Not authorized

No phase advance, `enabled=true`, principal enrollment, private-ledger creation, credential installation, OIDC configuration, budget activation, deployment, model call, automatic dispatch, branch or PR publication, workflow/security/ruleset change, research partition, research training, test-set access, research result or release is authorized by this proposal. Live operation is not ready and has not been demonstrated.
