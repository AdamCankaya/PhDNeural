# BASIL agent dispatch v1.0

**Disabled. Synthetic engineering only. No live model, token installation, security change or research approval.** Agent 04 maintains this extension to the [coordination protocol](../AGENT_COORDINATION_PROTOCOL.md) and [recovery runbook](../RECOVERY_RUNBOOK.md). See [deployment and incident response](OPERATIONS.md) and [evidence](EVIDENCE.md). See the [disabled governance acknowledgement pilot](PILOT.md) for the separate notice and signed receipt procedure.

A dispatch starts a new GitHub-hosted execution of a permanent role. It has no IDE session, local files, chat history, patient data, model checkpoints or test-set access. Durable role records, the reviewed source revision and a private ledger supply continuity. A missing record or uncertain owner stops work. The initial implementation permits narrow decisions and deterministic patches. It cannot resolve a general Python conflict or modify a research implementation.

## Data and authority flow

~~~mermaid
flowchart TD
    IDE[Registered principal or reserved callback] -->|workflow_dispatch on pinned main| Gate
    Gate[Check actor ID, exact request, phase and role] --> State[(Private ledger on separate repository)]
    Gate -->|Read public metadata only| GitHub[BRCA issues and referenced PR]
    State -->|Released role and budget reserved| Packet[Reviewed continuity and bounded task]
    Packet --> Model[Fresh read-only Codex job with OIDC]
    Model -->|Request ID and one enum| Verify[No secrets, deterministic verification]
    Verify -->|Recheck source, decision and lease| Finish[Trusted finalizer]
    Finish -->|Level 2 only| Draft[Create-only task ref and draft PR]
    Finish -->|Evidence and release| State
    Finish --> Notice[Sanitized result on issue 520]
    Notice -->|One approved resume or transient retry| Gate
    Human[Investigator] -->|Emergency off or manual stale recovery| State
~~~

The controller is [basil-agent-dispatch.yml](../../../../.github/workflows/basil-agent-dispatch.yml). [basil-agent-verify.yml](../../../../.github/workflows/basil-agent-verify.yml) runs credential-free checks on PRs and by manual dry run. The model never checks out the repository. Its evidence packet contains only selected reviewed documents, request fields, approved synthetic content and issue/PR metadata. Treat those documents as inputs requiring prior disclosure review. The runner discards comment text, PR descriptions, code from external refs and model prose. The model chooses a finite decision. Trusted code generates the resulting file. The verifier runs the offline rejection suite, checks scope and blocks malformed output. A fresh job independently recomputes the result and rechecks the lease. A draft PR requires owner review and downstream CI.

## Role and authorization matrix

| ID | Permanent routing identity | Permitted subject within a reviewed template |
|---|---|---|
| 01 | A | Acquisition and endpoint contracts |
| 02 | B | Sampling, partition and preprocessing contracts |
| 03 | C | Model and evaluation contracts |
| 04 | INTEGRATION | Integration evidence and readiness |
| 05 | SCIENTIFIC_REVIEW | Independent methodological critique |
| 06 | SCHOLARSHIP | Evidence and claim checks |
| 07 | RESEARCH_GOVERNANCE | Review of approval evidence, no approval authority |

These are potential roles. Main lacks the required machine registry at the initial baseline. [#535](https://github.com/AdamCankaya/PhDNeural/pull/535) proposes seven roles with automation disabled, including pending 07. Human acceptance of 05/06 documentation in [#532](https://github.com/AdamCankaya/PhDNeural/pull/532) cannot enable automation. A reviewed machine entry, explicit automation eligibility, correct identity and current records are required. A requesting login cannot select a different role. A shared personal account cannot authenticate seven agents separately.

| Level | Template | Exact write authority |
|---|---|---|
| 1 | `review` | None. Review of supplied metadata, continuity and parent evidence. Outcomes reviewed, needs-review or blocked. |
| 2 | `reconcile-doc` | One generated synthetic note under `BASIL/docs/dispatch_notes/agent_XX.md` only. |
| 2 | `test-fix` | One generated negative fixture under `BASIL/tests/dispatch_cases/agent_XX.json` only. No executable code. |
| 3 | No automated template | Merges, administration, enabling integrations or credentials, budget increases, destructive changes, external correspondence, access, research splits/training/test use, approvals, publication and release require the appropriate human authorities. |

Level 2 requires explicit scope adoption for each role first. It creates a new task ref and draft PR only. Existing work outside the finite generated forms blocks replacement. Model-generated workflows, arbitrary fixes, handoff edits, new permissions, branch protection changes, ledger policy changes and research gates have no publication route. Future extensions require a separate reviewed change, negative tests and approval. A reviewed note or fixture is neither a scientific decision nor evidence of a real benchmark.

## Request and coordination contract

Use [request.schema.json](../../../scripts/agent_dispatch/request.schema.json) with [policy.py](../../../scripts/agent_dispatch/policy.py) for relational checks. Generate requests with [make_request](../../../scripts/agent_dispatch/policy.py). Omit no fields. IDs are canonical UUIDv4. The source must equal the approved main SHA. The expected new branch is `dispatch/<target>/<request_id>`. Target and requester must differ. Only a fixed BRCA reference, typed template, bounded purpose, priority, version map, exact scope and prescribed acceptance text are valid. Dependencies must already have completed in the same ledger. External requests cannot supply parents. No arbitrary prompts are accepted.

Preserve all existing [#520](https://github.com/AdamCankaya/PhDNeural/issues/520) message types, five-minute active polling, immediate resumption checks, role or ALL routing, evidence links and cross-agent acknowledgements. Do not acknowledge an acknowledgement. This v1 extension defines these additional types. A workflow run and ledger are authoritative. A comment cannot start a run, grant ownership or change policy.

| Event | Evidence and routing |
|---|---|
| DISPATCH_REQUEST | Request UUID, source revision, target and template in the controlled submission. |
| DISPATCH_ACCEPTED | Conditional ledger write admitted this request. |
| DISPATCH_DEFERRED | Incumbent, missing release, contention, dependency or quota. Inspect run and retry only after resolution. |
| DISPATCH_STARTED | Run ID, lease and start timestamp in the private ledger. |
| DISPATCH_COMPLETE | Verified bounded result and draft PR number when applicable. |
| DISPATCH_FAILED | Failed verification, timeout or exhausted transient execution. |
| DISPATCH_BLOCKED | Missing authority, ambiguous recovery, prohibited output or explicit model refusal. |
| RESUME_REQUEST | One parent-bound read-only callback reserved after verified completion. |
| OWNERSHIP_RELEASED | Identity-bound local transition or finalizer release in the ledger. |

Keep intermediate events in the ledger or job summaries. Only publish material sanitized terminal updates on #520 for accepted BRCA requests. Include UUID, run link, outcome, revision and PR when present. No raw prompts, private state, paths, records, results or secrets. For unrelated matters use the applicable governance PR. An interrupted or rejected admission can leave only a run record. No duplicate notices on ambiguous delivery.

## Research restrictions

All five P0 conditions and the 18-item register remain independent of dispatch. Require lifecycle isolation, verifiable provenance and parents, zero synthetic promotion, mandatory negative tests and the separate authorization and release gate. No real, public patient-derived or de-identified records in dispatch. No automatic contact with outside reviewers. No callbacks solely to acknowledge a message.

## References

- [OpenAI Codex Action at the reviewed pin](https://github.com/openai/codex-action/tree/72a8252ca7bc8723ad872daa57b92783c378dc11), [noninteractive execution](https://developers.openai.com/codex/noninteractive/) and [GitHub workload identity federation](https://developers.openai.com/api/docs/guides/workload-identity-federation/github-actions).
- GitHub [dispatch events](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows), [token recursion rules](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/trigger-a-workflow), [workflow permissions](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax), [concurrency](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-workflow-concurrency), [OIDC](https://docs.github.com/en/actions/concepts/security/openid-connect), [environments](https://docs.github.com/en/actions/concepts/workflows-and-actions/deployment-environments) and [hosted runners](https://docs.github.com/en/actions/concepts/runners/github-hosted-runners).
