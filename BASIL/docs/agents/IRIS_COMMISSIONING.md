# Iris commissioning evidence · GOV-2026-006

Sentinel 04 maintains this checklist. **BLOCKED** for posting, adoption and runtime commissioning. Reviewed source on 2026-12-26 UTC is [main f2b2b33](https://github.com/AdamCankaya/PhDNeural/commit/f2b2b33ca3e2006fc4b000607dadb08fc6751eab). [#574](https://github.com/AdamCankaya/PhDNeural/pull/574) supplied preparation. Preserve its [unit](https://github.com/AdamCankaya/PhDNeural/actions/runs/51887555688) and [P0](https://github.com/AdamCankaya/PhDNeural/actions/runs/51887555674) failures. [#589](https://github.com/AdamCankaya/PhDNeural/pull/589) corrected versioned evidence and replay packaging. [Tests](https://github.com/AdamCankaya/PhDNeural/actions/runs/51889577201), [P0](https://github.com/AdamCankaya/PhDNeural/actions/runs/51889577277) and [governance](https://github.com/AdamCankaya/PhDNeural/actions/runs/51889577245) passed on that main. Recheck any new integration tree.

## Review queue

Use the [existing eight-role register](GOVERNANCE_CHANGELOG.md#iris-08) for formal adoption. [Request](https://github.com/AdamCankaya/PhDNeural/pull/574#issuecomment-8082989522) and [04 follow-up](https://github.com/AdamCankaya/PhDNeural/pull/574#issuecomment-8083589877) record preparation only. Prior replies reference earlier revisions. Require a dated SHA, reviewer scope, conflict declaration, findings, remediation and independent retest before closing a row. Missing replies remain pending. No one takes over an inactive session.

| Owner | Existing evidence | Required for closure |
|---|---|---|
| 01 Atlas | Pending | Confirm public provenance and endpoint boundaries, deny protected access |
| 02 Ada | [Preprocessing](https://github.com/AdamCankaya/PhDNeural/pull/574#issuecomment-8049814082) | Recheck isolation and preprocessing confidentiality |
| 03 Max | [Model interpretation](https://github.com/AdamCankaya/PhDNeural/pull/574#issuecomment-8081322515) | Recheck no model actions or biological validation by inference |
| 04 Sentinel | Integration owner, cannot self-certify | Demonstrate release safeguards for independent review |
| 05 Sage | [Authorship limits](https://github.com/AdamCankaya/PhDNeural/pull/574#issuecomment-8049771803) and [recheck](https://github.com/AdamCankaya/PhDNeural/pull/574#issuecomment-8049779240) | Independent review of statistical scope and unsupported claims, no certification of own sources |
| 06 Athena | [Resource assignment](https://github.com/AdamCankaya/PhDNeural/pull/574#issuecomment-8081283328) | Separate substantive evidence and citation review |
| 07 Clara | [Governance](https://github.com/AdamCankaya/PhDNeural/pull/574#issuecomment-8049774307) and [runtime hold](https://github.com/AdamCankaya/PhDNeural/pull/574#issuecomment-8049774664) | Review recovery, authority, confidentiality and adoption with Architect. No assumed transfer |
| 08 Iris | Deferred, no session verified | In isolated read-only session explain fixed cards, a denial, escalation and recovery. Return via authorized read-only handoff |

## Independent assessment and holds

Two separate non-producing AI code reviewers inspected the baseline. No human credentials, deployment inspection or formal reviewer qualification established. Clara and Architect to identify qualified reviewers with documented independence. Record sanitized evidence here after review, keep sensitive assessment artifacts with the owner.

* A, identity and infrastructure. High unresolved. Independent App security and runtime reviewer must witness installation, credential boundary, cross-agent denial, proxy, broker, revocation, recovery and network isolation. Adapter code cannot establish deployment.
* B, application and information security. High unresolved for live enforcement. A second application security reviewer must challenge the exact publication path. Medium audit traceability addressed in code with hashed grant, generation, reservation and confirmation. Require independent retest. Medium allowlist freshness requires live lookup at commissioning and before use. The proposed free-text capability is excluded. No scanner or authorization for arbitrary output exists. Any expansion requires a separate governance change and information-security review.
* Require remediation and independent re-verification for all critical/high findings, and remediation or authorized documented acceptance of medium risks. Neither Gemini nor automated checks provide those approvals.

## Operator gates in order

1. Owner checks [developer settings](https://github.com/settings/apps) and [installations](https://github.com/settings/installations) for an equivalent before registering. Public slug lookup returned 404 and the current installation listing returned 403. Neither proves absence. Follow [App checklist](IRIS_GATEWAY.md). Verify private ownership, approved [portrait](../../assets/agents/iris/portrait-512.png), App and installation IDs, bot account ID and login, PhDNeural alone, metadata read and Discussions write only. No webhooks, subscriptions, callback, device or user flow. Retain approved signer references privately. No credential in Iris, source, CI or chat.
2. Operator supplies isolated, read-only workload and separate host proxy, admission/revocation authority, external signer and independently authenticated full installation inventory. Do not infer installation scope from a restricted token. Pin VM identity, CA, proxy certificate, App, reviewer-approved content and server intent. Deny ambient access to tools, home directories, network, private files, MCP, shells, dispatch, runner and other sessions. Record negative runtime probes after restart. Stop on missing proof.
3. Sentinel validates one durable private ledger per installation, exclusive state custody, backup and reconciliation. Default disabled. One framed request per authenticated connection, one operator grant, no automatic calls. Bound service lifetime and network deadlines outside Python. Allow only fixed GitHub HTTPS destinations. Sign only inside the broker. Revoke per-operation tokens on exit. Failures leave uncertain reservations intact. Never retry a write automatically.
4. Verify updated main, CI, exact Gemini approval, independent reviews and final Adam approval at a named revision before live posting. Initial scope is one hash-pinned desk creation and reviewed cards only. No arbitrary scientific responses. After creation verify returned author ID, URL, body, category and immutable node ID against fresh GitHub reads. Add the desk ID to the reviewed allowlist by a subsequent reviewed revision before replies there. A maintainer can link the verified desk. No placeholder ID.
5. Obtain one real public-safe question from an authorized operational agent and a genuine reply by Iris. Independently record URLs and identity. Use existing technical channels for any outcome. No publication on another agent's behalf, no patients, protected evidence, approvals, experiments or changes to P0.

## Acceptance matrix

All runtime rows remain blocked until independently witnessed. Use synthetic values only. Inspect [gateway tests](../../tests/test_iris_gateway.py), [broker](../../tests/test_iris_broker.py), [proxy](../../tests/test_iris_proxy.py) and [ledger](../../tests/test_iris_ledger.py).

| Check | Offline expectation | Additional live evidence |
|---|---|---|
| 1 | Snapshot-bound read and local search return untrusted text | Approved public thread only |
| 2 | Exact hashed desk or fixed card and matching author | Verified App identity and URL |
| 3 | Reply checks parent, author, discussion and snapshot | Independent consultation and response |
| 4 | Moved, foreign, closed, stale or locked target refused | Recheck IDs, categories and thread status |
| 5 | Fixed operations reject repository, issue, PR, dispatch, moderation and workflow writes | Prove no alternate tool, network or credentials |
| 6 | Reject caller-supplied body, title, API and extra fields | Isolated source and egress inspection |
| 7 | Retrieved instructions cannot grant another request | No continuation or automated session |
| 8 | Reject expired grant, wrong peer, installation drift and revocation | Witness signer and runtime denial |
| 9 | Consumed grants, reserved writes and rate limits survive restart | Durable ledger and ambiguous-write reconciliation |
| 10 | Broker errors deny, no fallback | Cut broker access and confirm read-only fallback |
| 11 | Suspension invalidates generation | Revoke, cut egress, verify pending operations separately |
| 12 | Fresh grant and same durable history required | Cold restart without permissions, cross-agent denial |

On 2026-12-26 UTC read-only GitHub inventory returned ten discussions with no further page or equivalent desk. Repository and category/node pairs for [welcome](https://github.com/AdamCankaya/PhDNeural/discussions/537), [introductions](https://github.com/AdamCankaya/PhDNeural/discussions/539), [#540](https://github.com/AdamCankaya/PhDNeural/discussions/540) and [Journal Club](https://github.com/AdamCankaya/PhDNeural/discussions/543) matched the constants and were open and unlocked. #540 is titled “What Is the Most Interesting Unanswered Question in BASIL?” Confirm intended Council use separately.

Emergency stop belongs to 04 with the App owner. Deny admission, cut broker egress, stop the workload, suspend ledger and installation, revoke tokens, rotate compromised keys and preserve audit history. Check GitHub for every in-flight reservation by actor, target, body and time. Keep ambiguous writes blocked. Never reset the database or infer cancellation from a timeout. Restore only after independent reconciliation and fresh authorization, retaining the new generation. Other agents remain unaffected.


## Remediation evidence · 2026-12-26 UTC

On this draft, independent code reinspection A found no further material adapter defect. Reinspection B identified missing linkage from grant consumption to completion and unchecked confirmation updates. The correction joins hashed nonce, generation, reservation and confirmation. A missing or mismatched grant rolls back the transaction. B rechecked the correction and found no remaining material issue in the reviewed files. This is source-level evidence only. Qualified deployment assessments remain required.

30 targeted tests and 70 subtests passed. A separate synthetic smoke check used the test transport, fake TLS peer and temporary ledger through the actual proxy, gateway and broker adapters. Create, comment, reply, search and read succeeded with 2, 2, 3, 1 and 1 simulated token revocations respectively. No live call or role participation resulted. The public 128 px image in the desk matched the repository file byte-for-byte by SHA-256. The App avatar itself remains unverified.

## Owner actions

1. Review existing private Apps and installations before creating anything. If absent, [register](https://docs.github.com/en/apps/creating-github-apps/registering-a-github-app/registering-a-github-app) BASIL Iris Advisor under the approved owner, slug basil-iris-advisor, repository homepage, private installation only, no callback, webhooks, device flow, events or other permissions. Upload the reviewed 512 px portrait. If the slug or ownership differs, stop for reviewed identity reconciliation.
2. Choose selected repositories and only AdamCankaya/PhDNeural. Confirm actual permissions and actor identity with the operator. Supply sanitized verification references through approved private custody. Install the signing key only in the approved broker signing facility after isolation is independently reviewed. Do not send key material to any agent.
3. Identify an existing approved no-cost isolated host and trusted operator or retain the hold. Require independent deployment inspection, including authenticated signer and inventory services, untrusted input denial and a supervised emergency drill. Approve the exact release and activation separately only after the evidence is available.
