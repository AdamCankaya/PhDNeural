# Agent 04 dispatch verification

## Baseline and scope

The isolated branch `infra/basil-agent-dispatch-04` starts from main `fb43ec0964ef684ffcb5f6e2d901d370a86300a6`. The source for any live run must be on approved main at the configured exact SHA. No role PRs were merged or overlaid. [#520](https://github.com/AdamCankaya/PhDNeural/issues/520) and [#492](https://github.com/AdamCankaya/PhDNeural/issues/492) remain open. The existing [P0 work](https://github.com/AdamCankaya/PhDNeural/pull/523) remains separate.

Inspected the main registry and protocols, pending [seven-role proposal](https://github.com/AdamCankaya/PhDNeural/pull/535) at `442d9337`, the Agent 04 recovery and continuity records and role-specific owner branches. Agent 03 supplied [completion evidence](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7933923052) for unchanged implementation `4ceba33` and updated continuity `baa8944`. There was no request to change the real implementation. No actor or proposed role was enrolled in live automation.

## Offline results

Windows, Python 3.14.8, pytest 9.2.0, PyYAML 6.0.5, NumPy 2.5.5, scikit-learn 1.10.0, torch 2.16.0. Installed from BASIL/docker/requirements.txt plus pytest. Dependency check passed.

| Check | Observed result |
|---|---|
| Offline dispatch tests including policy, patch, replay and mocked workflow stages | 34 passed, zero skipped |
| Repository pytest on the isolated baseline plus dispatcher | 85 tests and 15 subtests passed, zero skipped |
| Offline continuity validator and compileall over BASIL/src, scripts and tests | Passed |
| Mock Git replay | Temporary main unchanged. Exactly one fabricated role 03 note modified on a new branch. Two requests, both released, no network writes or model calls. |
| Mock controller and publication | Stubbed API tree, create-only branch and draft PR. One role 03 decision, one run-bound role 04 review and one publisher call. |
| Two independent post-implementation reviews | Initial signer, ownership, returned-run binding, concurrency and recovery issues addressed. Both reviewers reported no remaining High or Medium code regressions in their follow-ups. A Windows cache warning in an independent run did not affect assertions. The additional mocked workflow test passed in the final parent run. |

The local linked-file negative test uses a hardlink when Windows denies creation of a symlink. The hosted Linux test exercises symlinks. Other cases include disabled launch, duplicate JSON, impersonation, invalid templates, cross-role files, forged and repeated callbacks, elapsed leases, missing records, verification failures, capacity, daily units, failed delivery and ambiguous release. The local mock sign verification uses a stub. No investigator keys or tokens were generated, installed or tested.

## Independent findings and disposition

- Replaced a mutable principal map with a reviewed, empty-by-default policy, authenticated GitHub IDs and signed role-specific envelopes. The submitter must account for every local workspace. Unknown and inactive roles stay blocked.
- Bound callbacks and retries to the private ledger, the returned workflow run ID and one consumed request. Serialized ledger jobs, kept optimistic collision checks, prohibited expired takeover and introduced quarantine after interruption.
- Kept notice reservations and receipts separate. Failed or ambiguous writes require reconciliation. Replaying publication cannot overwrite a branch. The only automated retry is a pre-publication transient read.
- Separated model credentials, verification and publication. The model selects a constrained outcome and cannot submit arbitrary file contents. There is no clinical input, model training or empirical output path in this pilot.

## Remaining gates

Check the exact PR head in GitHub Actions for the separate Linux PR dry run. The manual default-branch route, production OIDC exchange, role keys, third-party credential provisioning, protected environments, ledger contention across real runners, draft PR permissions, notifications, emergency shutdown and returned-run continuation have not been commissioned. See [the rollout](OPERATIONS.md). Repository Actions defaults were read-only with PR creation disabled, and main's required checks were off at inspection. No change to those settings was made. M3, P0, institutional authorization and scientific decisions are independent of this work.
