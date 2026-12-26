# Subscription-first dispatch decision

Additional API allowance is **USD 0**, including retries. No paid fallback, new infrastructure, runner changes, credential forwarding or automatic local launches. Preserve both TSA Hetzner runners. This is a companion to [commissioning](COMMISSIONING.md), with deployment.json and the private ledger retaining authority.

## Evidence and identity

[Dry run 51876638214](https://github.com/AdamCankaya/PhDNeural/actions/runs/51876638214) on main fcd4e1c782e6694056801c4573acf7acac045215 took 23 seconds on 2026-12-26 UTC. Job 160386015255 passed 34 tests. Live admission, model, verification, publication and continuation paths were skipped. This does not establish receipt support on draft #575. Offline, run python -m agent_dispatch.pilot with the project interpreter and PYTHONPATH=BASIL/scripts. Its data, role release and verification are fixtures. No actual role has been awakened.

|Role|Proposed eligibility only|Current grant|
|---|---|---|
|01 Atlas|Future provenance documentation|None|
|02 Ada|Future synthetic pipeline review|None|
|03 Max|First synthetic review receiver if explicitly released|None|
|04 Sentinel|First requester, no self-approval|None|
|05 Sage|Future independent methods review|None|
|06 Athena|Future reference review|None|
|07 Clara|Future administrative evidence review|None|
|08 Iris|Excluded, advisory only|None|

For every row preserve local custody until proven otherwise. No branch or path grant, execution, continuation or signing authority is inferred. Use the [registry](../agent_registry.json) and each incumbent's ROLE, HANDOFF and DECISIONS for recovery. For AdamCankaya/PhDNeural only, start with two distinct approved principals, numeric actor IDs and separate signing key references mapped to 04 and 03. Verify current checkout, signed release and independent reviewer approval against the exact main SHA. No writer or changed paths. Never infer identity from shared login. Escalate uncertainty to Sentinel and Adam.

## Supported interfaces

Local CLI 0.179.0 exposed exec resume help. No model or sign-in probe was performed. [CLI](https://developers.openai.com/codex/noninteractive/) can use [local authentication](https://developers.openai.com/codex/auth/). A user can resume an accessible authorized thread by exact ID. [App Server](https://developers.openai.com/codex/app-server/) supports thread/resume then turn/start and [SDK](https://developers.openai.com/codex/sdk/) supports resumeThread. These require an authorized client and compatible history. No supported general remote wake of an arbitrary closed desktop or IDE conversation was established. Never target the last session implicitly. [Subagents](https://developers.openai.com/codex/subagents/) share usage constraints and cannot confer permanent custody. Cloud tasks, GitHub Apps, Actions and MCP can route work or return evidence within their permissions. None establishes access to an incumbent local conversation.

* A. Prefer an owner-attended fresh read-only role using existing [ChatGPT allowance](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan). Manual launch and result collection now. Automated routing needs a separately reviewed local controller with exclusive custody, isolated public synthetic inputs, no tools or alternate credentials, fixed output schema, independent verification and signed return. Require demonstrable included usage only with overages disabled. Stop on unknown accounting. No login export or service proposed for immediate deployment.
* B. Hybrid keeps interactive context local and routes selected fresh requests to a separately approved API project. Moderate integration work plus ledger, federation and egress isolation. Human handles exceptions and quota exhaustion. No session transfer.
* C. Fully hosted API can eventually route verified outputs and approved continuations without an attended client. Highest setup and incident burden. Requires all deployment phases, provider availability and independently enforced limits. Hosted workflow identity cannot spend a ChatGPT subscription.

## Illustrative cost worksheet

[GPT-5.4 mini](https://developers.openai.com/api/docs/models/gpt-5.4-mini) at $0.75/M input and $4.50/M output gives $0.012 per 10k input and 1k output invocation. This is a comparison unit, not model selection. Count all attempts, retries and continuations. Subscription-only incremental spend remains $0. Hybrid pays for the API subset. Fully hosted pays for all calls. Assume 30 days and five standard Ubuntu minutes per call.

|Profile|Calls/day, month|Expected USD/day, month|Minutes/day, month|Proposed hard USD/day, month if separately approved|
|---|---|---|---|---|
|Minimal read-only, once|1, 1|0.012, 0.012|5, 5|0.02, 0.02|
|Normal bounded|4, 120|0.048, 1.44|20, 600|0.08, 2.40|
|Expanded teams|8, 240|0.096, 2.88|40, 1200|0.16, 4.80|

Before any paid use reserve worst-case tokens including reasoning against $0.02 per attempt and role limits of 1/2/4 attempts per rolling day respectively. Reject over-budget calls before admission. Require atomic rolling-day and monthly reservations, durable reconciliation, warning at 80%, hard stop at 100%, and hold on unknown usage. These dollar limits are proposals only. Existing unit ceilings do not enforce dollar limits. Pilot concurrency one, no retry or continuation. Later never exceed existing ceilings of two concurrent, 30 minutes, one retry, depth three and eight daily units. Re-price before commissioning. [Standard public GitHub runners](https://docs.github.com/en/billing/concepts/product-billing/github-actions) have free compute. Check artifact retention, ledger, Gemini and any ancillary charges separately. Block unknown additional costs.
