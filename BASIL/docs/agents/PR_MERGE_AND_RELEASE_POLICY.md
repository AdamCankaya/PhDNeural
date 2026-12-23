# Pull request merge and release policy

**GOV-2026-003 · version 1.0.0 · G2 material · Red change · 23 December 2026 UTC**

The Principal Investigator assigned permanent operational merge management to 04 Sentinel. The standing directive applies immediately to qualifying routine work within existing rules. This text is proposed until independently reviewed, expressly approved by the investigator at the exact final head and merged. Check the approved branch, [change log](GOVERNANCE_CHANGELOG.md), source PR and [merge register](PR_MERGE_REGISTER.md) before acting. An unmerged copy cannot expand authority.

## Authority and routing

The investigator retains final authority over governance, repository security, exceptions, scientific decisions, research execution and releases. Institutional, clinical and specialist requirements still apply. Sentinel administers the queue and executes permitted merges. No other role may infer merge permission from its assignment. No agent can grant research permission, waive checks, approve its own substantive work, dismiss objections to unblock a PR or use administrative bypass. Silence, shared credentials, Commons messages and passing checks establish no approval.

Authors retain their implementation, documentation, regression tests, fixes, evidence and branch custody. Send the PR link, exact head and target, changed scope, dependencies, test runs including skips, audit results, unresolved issues, approvals and recovery point to 04 on the PR. Use [the coordination protocol](AGENT_COORDINATION_PROTOCOL.md) for material BRCA dependencies only. Never post private evidence. Keep [#492](https://github.com/AdamCankaya/PhDNeural/issues/492) and [#520](https://github.com/AdamCankaya/PhDNeural/issues/520) open.

## Classify the complete effect

Use the highest applicable category, including inherited changes in stacks. Raise uncertain cases. Split independent work only when its prerequisites and review coverage remain intact.

| Category | Scope | Authority and evidence beyond the common checks |
|---|---|---|
| Green · low | Editorial or formatting fixes, verified generated parity, routine continuity or recovery records without changed authority, behavior or research implications | Standing delegation. Check ownership, original sources, links, history and applicable validators. Independent review for any 04 contribution. |
| Amber · moderate | Nonprivileged implementation, synthetic fixtures, tests, internal contracts, validation, preprocessing, model/evaluation code and behavioral refactoring confined to approved scope | Standing delegation only with independent technical review on the exact head, full applicable manual and automated checks, required audits and verified corrections. No unresolved scientific, authorization or security issue in scope. |
| Red · high | Real data processing, protected storage, access, provenance trust, approval mechanisms, isolation changes, endpoint/partition/holdout freeze, scientific governance, ethics, institutional requirements, agent authority, ownership, permanent policy, security, privileged CI or enforcement, permissions, autonomous dispatch, spending, publication, releases or any weakened protection | Require explicit investigator approval naming the final full SHA, specialist review, independent verification and complete required GitHub evidence. Approval covers only its documented scope. A changed head requires new approval. |

Do not repeatedly request routine permission. Escalate exceptions to the investigator with the PR, exact revision, risk, evidence, independent reviewer, alternatives and impact. Pause only affected work. No exception can substitute for repository protections or outside authority. No deployment, dispatch, service enrollment, credential installation or paid execution follows from merging.

## Assign review by subject

| Reviewer | Independent scope, when qualified and uninvolved |
|---|---|
| 01 Atlas | Acquisition, source integrity, inventory, provenance and clinical endpoint implementation |
| 02 Ada | Data infrastructure, validation, preprocessing, participant separation and leakage |
| 03 Max | Models, experiments, evaluation and reproducibility |
| 04 Sentinel | Integration, engineering readiness, CI, research integrity and merge evidence |
| 05 Sage | Scientific and statistical validity, study design, bias and interpretation |
| 06 Athena | Literature, citations, scholarly evidence, dissertation and publication documentation |
| 07 Clara | Governance compliance, institutional requirements, readiness and human decision evidence |
| Principal Investigator | Reserved decisions, Red revision approvals, governance and exceptions |

Recuse contributors from independent acceptance. Name an uninvolved qualified alternate or ask the investigator to designate one. For 04 work, obtain a separate assessment including scope, reviewer, exact SHA, findings and retest. An independent technical or read-only audit is distinct from GitHub approval. Sessions sharing an account are one GitHub principal. If a distinct authorized reviewer is required and unavailable, block that merge and escalate. Preserve the [separate evidence rules](GOVERNANCE_CHANGE_PROTOCOL.md) for governance closeout.

## Before every merge

1. Reconcile the register with every page of live open PRs including drafts. Check author and actual owner, approved repository and destination, current head and base SHAs, merge base, review threads, objections, draft state, review decisions, protections, rulesets, queue and permitted methods. Verify issue-closing references. Do not merge superseded proposals by inference.
2. Inspect the three-dot diff and predicted merge tree against the current target. Check file ownership, sensitive materials, scope, prerequisites, overlapping stacks, historical records and custody. Sequence dependencies before consumers. Return private paths and disputes to their owners privately. Coordinate shared conflicts through 04. Preserve both histories and re-review the resolved tree. Never force-push, overwrite active work, discard drafts or close proposals unilaterally.
3. Verify named checks, producer, run event, revision, conclusions and coverage. Absence, skips, stale results and partial runs need investigation. Stop on any failed mandatory check. Follow [AGENTS.md](../../../AGENTS.md) for the project interpreter, disjoint workers, tests, compilation, lint where installed and two independent post-test audits for multi-file or logic changes. Resolve and recheck High and Medium findings. Validate continuity, governance and recovery for documentation. Check combined contracts and isolation where affected.
4. Enforce the [P0 amendment](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7904482795) and its 18-item checklist. Keep real and synthetic storage, identities, caches, derivatives and outputs separate. Reject missing, conflicting, substituted or untrusted lineage. Never promote synthetic artifacts, labels or findings into research. Preserve adversarial rejection tests. Keep patient operations, partitioning, training, evaluation, holdout access and scientific release blocked until independently authorized. Use only independently fabricated fixtures. Engineering acceptance alone cannot satisfy a research gate.
5. Record risk, recovery point, approvals and reviews. Re-read live head, target and checks immediately before execution. Stop on a changed revision or base and refresh affected evidence. Use the configured queue if required. Otherwise prefer a permitted history-preserving merge bound to the reviewed head. Never use override flags or delete branches. A timeout is an unknown outcome. Read the PR and target before any retry.

## After every merge and on failure

Verify the actual commit, parents and tree against the expected target and head, or equivalent content for another permitted method. Check main CI, rerun affected verification, confirm P0 and issue status and inspect downstream mergeability again. Record links, time, SHA, base, result and follow-up in the register. Retain PR discussions, scoped audit evidence, previous commits, branches and worktrees. Keep verification pending until results are evidenced. Avoid register-only loops by checkpointing batches and recording the register PR’s own head in its PR conversation.

On regression suspend dependent merges, preserve logs privately and notify responsible owners. Compare the last verified tree and reproduce with fabricated inputs. Prepare a reviewed recovery or revert PR against the current target with affected checks and impact assessment. Escalate protected or destructive recovery to the investigator. No history rewriting. Reverify the restored state and downstream candidates before resuming.

## Succession and adoption

At startup and after interruption follow [recovery](RECOVERY_RUNBOOK.md). Verify writer release and receiving custody or investigator reassignment before writing. Reconcile live PRs, the register, unresolved merge attempts, pending reviews and exact approvals. At handoff record completed merges, live blockers, recovery references and next actions in the register and role records. Monitor only in authorized active sessions. No local schedule or new automation.

Once approved and merged, 04 records the source PR, approved head and effective main SHA in the governance evidence ledger. Distribute one versioned request on the governance PR to all seven roles and a scoped BRCA reference on #520. Require numeric acknowledgements, impact, owner-specific ROLE/HANDOFF/DECISIONS reconciliation, evidence and blockers. Verify independently, including 04 through an uninvolved reviewer. Track inactive owners as pending and publish one consolidated report. No acknowledgement or register maintenance triggers a new adoption cycle.
