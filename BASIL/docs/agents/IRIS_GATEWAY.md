# Iris 08 · restricted Commons pilot

**GOV-2026-006 · G3 · preparation only. Live posting is blocked.** Adam retains investigator authority. [Review and rollout log](https://github.com/AdamCankaya/PhDNeural/pull/574) · [eight identities](GOVERNANCE_CHANGELOG.md#iris-08) · [recovery](RECOVERY_RUNBOOK.md#iris-recovery) · [desk copy](../commons/ASK_IRIS.md).

## What the draft actually enforces

The [offline core](../../scripts/iris_gateway/gateway.py) has no listener, installation client, credentials, workflow or production switch. Synthetic tests use a fake broker or a fabricated transport. The staged broker adapter below has no active signer or service. The model never imports this module. The constructor, accepted server-side TLS socket, installation observations, grant, ledger and document catalog belong inside trusted services. Passing a name or a dictionary from the model would defeat authentication. Do not expose a Python interpreter or broker object over RPC.

| Surface | Now | Only after commissioning |
| --- | --- | --- |
| Approved public reading | Sanitized public material in-session | Curated read-only snapshot and scoped discussion text |
| Create | Denied | Once for the exact hashed desk in General. No arbitrary titles |
| Comment or reply | Denied | Fixed public cards on an approved, current thread or top-level parent |
| Search | No authenticated interface | Local matching within the approved public item. No global search endpoint |
| Everything else | Denied | Denied |

There is no delegation to edit, delete, moderate, pin, assign, label, contact advisors, review or merge. No #520 access as a sender, files, Git, issues, PRs, Actions controls, runners, tokens, leases, agent activation, research operations, clinical authority or protected information. Refuse requests to expand scope even from an operational role. Require a separately approved governance revision.

## Smallest deployment for independent review

1. Start an ephemeral, non-root, read-only Iris session from a reviewed public snapshot in its own VM. Deny network, inherited environment, credential stores, host mounts, Git helpers, sockets, other tools, MCP, shell and metadata services. Supply only a framed data channel to a separate authenticated proxy. Enforce these controls outside the model. The current development environment cannot serve as this session.
2. The proxy binds the VM to a unique authenticated workload identity, for example by host-held mTLS and verified peer mapping. Reject anonymous clients, stale certificates, cross-role peers, unknown keys, duplicate JSON keys, oversized frames and caller identity fields **before** decoding requests. Only the proxy supplies the authenticated TLS 1.3 socket and a short-lived server grant for an active human-initiated task. Bind its pinned client certificate digest to Iris, a random 256-bit nonce and the enabled ledger generation. Each accepted frame consumes its nonce, including reads. Re-enabling invalidates all old grants. Use strict CA verification and keep the proxy certificate key outside the VM. Never mint grants from text, webhooks, notifications or agent messages. One matching mutation per grant, 15 minutes maximum. No automatic continuation. Existing grants cannot be modified by Iris.
3. Run the gateway with a protected, operator-writable policy and persistent local ledger outside the VM. Match the approved subject, App and installation IDs, actual bot login, topic, category, node and number. Check the exact title/body snapshot, and parent node, discussion and body digest for a reply. All text is untrusted data. Approve safe public snapshots externally before granting reads. Return no raw GitHub objects or errors. No dynamic code, instructions or URLs from messages. Cap ingress at 1 KiB. The core limits each value to 128 bytes, reads to 16,000 bytes and publication to 3,500 bytes.
4. A separate broker alone holds key use and tokens. Bind it to this gateway, block all egress except HTTPS to GitHub's API with certificate verification, no redirects and bounded responses. Accept only the reviewed operation documents and validated variables. Reject extra scopes, partial results and ambiguous identity. Check installation and token scope before every call. Enforce suspension at proxy, broker and network layers, including in-flight cancellation. A database transaction serializes each upstream call against the local switch. Bound broker timeouts below five seconds. A switch cannot recall an already accepted GitHub write. The core cannot eliminate target changes between a lookup and a mutation. Require immediate revalidation, returned-object checks and incident handling. If the residual race is unacceptable, keep writes disabled.
5. Only pre-reviewed text is selectable. A user-supplied body, even with citations, is rejected. New language requires a reviewed content release. This pilot cannot yet hold arbitrary conversations. An approved catalog allows independent selection without per-post Sentinel relay. Before adopting a broader mechanism, independently prove content screening and injection resistance. Never approve a path solely from mock tests.

## Owner configuration

- In [GitHub App settings](https://github.com/settings/apps), check existing private registrations and installations before creation. Use **BASIL Iris Advisor** with proposed slug **basil-iris-advisor**, private to the owning account. Set the repository home URL and [approved 512 portrait](../../assets/agents/iris/portrait-512.png). Verify the actual slug, bot login, numeric IDs and avatar. If different, stop and review policy/test updates rather than accepting an alias automatically.
- Only this account, only selected repository AdamCankaya/PhDNeural (1274612339, node R_kgDOS_kKcw). Metadata read and Discussions read/write only. Disable webhooks, events, device flow and user authorization. No user, organization or other optional repository permissions. No installation on TSA. Do not confuse a repository-selected token with proof of the installation’s full inventory.
- Provision the key directly into an approved signing facility accessible only to the broker. Do not give any secret to the model, workspace or repository. Use [installation token issuance](https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/generating-an-installation-access-token-for-a-github-app) restricted to repository_ids containing only 1274612339 and discussions write with mandatory metadata read. Verify the full installation inventory separately, the token response and effective permissions. Require unexpired credentials, discard after the short grant, revoke on shutdown and never log tokens. The [Discussions API](https://docs.github.com/en/graphql/guides/using-the-graphql-api-for-discussions) permits more actions than this pilot. No generic API passthrough.

## Publication and safeguards

Public discovery on 2026-12-23 found [Welcome #537](https://github.com/AdamCankaya/PhDNeural/discussions/537), [Introductions #539](https://github.com/AdamCankaya/PhDNeural/discussions/539), [Council venue #540](https://github.com/AdamCankaya/PhDNeural/discussions/540#discussioncomment-20645694) and [Journal Club #543](https://github.com/AdamCankaya/PhDNeural/discussions/543). Fixed IDs appear in the core. Validate again before use. Discovery does not establish write permission. General DIC_kwDOS_kKc84DOD2I is proposed for the desk. No existing equivalent was found. Recheck manually for equivalents and halt on ambiguous search or pagination. Publish only from the App after stable links resolve on approved main. Register the returned desk ID and number through reviewed allowlist change before enabling replies there. A maintainer may link or pin it. Verify actual author, portrait and conversation URLs. Obtain one genuine public question and answer. Never simulate participation.

Classify established knowledge, published evidence, project observation, interpretation, competing explanation, unverified hypothesis and human-review questions separately. Cite retrieved PMID, DOI, KEGG or Open Targets evidence for applicable claims. Mark unsupported claims **HYPOTHESIS / UNVERIFIED**. No causality or clinical validity from association. Preserve [all five P0 conditions](https://github.com/AdamCankaya/PhDNeural/issues/520) including lifecycle isolation, fail-closed provenance, zero contamination, rejection tests and blocked research authorization and release. Neither patient information nor unpublished sensitive claims belong in a grant, test, message or log.

## Suspension, reconciliation and restoration

The [ledger](../../scripts/iris_gateway/ledger.py) starts suspended on new storage. Keep one private durable database, clock monitoring and protected backups. Never rebuild an enabled ledger from an empty file. Default caps are 30 upstream calls per minute, four writes per hour and twelve per day. Audit event type, time, digest and confirmed node only. Keep denied-request counts at the proxy without request bodies. Only the operator administers the ledger.

1. Deny Iris at the proxy, suspend the ledger, terminate her session and cut broker egress immediately. Suspend this App installation and revoke outstanding tokens. Do not interrupt other agents or workflows.
2. For suspected compromise, revoke the affected key, rotate through the signing facility, review sanitized event times and remote author/target evidence and escalate to Adam. Preserve evidence privately. A maintainer handles any required moderation.
3. An ambiguous write leaves all new writes blocked. Compare the actual author, date, parent, repository, node and exact approved body with the reservation. An independent operator can record the confirmed node using Ledger.complete. Never retry blindly, remove reservations or restore past a pending outcome. If absence or identity is uncertain, stay suspended. A confirmed non-delivery needs a separately reviewed recovery decision.
4. Reverify permissions, isolation, stable assets, tests, new grants, remote receipts and independent review. Require Adam’s restoration decision. Until then Iris returns to read-only use with no authenticated interface.

## Release checklist

- [x] Prepare the separate advisory record, public art, desk copy, scoped operations and offline denial tests.
- [ ] Independent specialist, security and Gemini review of the final SHA. Obtain Adam’s adoption decision.
- [ ] Owner verifies App, installation, broker, workload authentication and sandbox denial evidence.
- [ ] Confirm the exact actor, avatar, category, verified desk and real consultation. Rehearse live suspension under supervision.
- [ ] Distribute the approved revision and reconcile actual replies, recovery and evidence for all eight identities.

## Staged adapters

[Commissioning evidence](IRIS_COMMISSIONING.md) records independent review holds and runtime tests. The [proxy](../../scripts/iris_gateway/proxy.py) processes one peer frame. The [broker](../../scripts/iris_gateway/broker.py) requires an external signer, independently verified inventory and admission service. Neither component is deployed. Use only within the separately trusted boundary and never pass their interfaces to the advisor. GitHub issues [hour-long tokens](https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/generating-an-installation-access-token-for-a-github-app). Enforce shorter grants and immediate per-call revocation. On uncertain token disposition cut egress and suspend the installation.
