# BASIL permanent agent registry

## Roles

IDs survive changes of operator, machine, phase and branch. The links open each role's complete charter including its file boundaries, acceptance criteria, exclusions and escalation duties. HANDOFF.md and DECISIONS.md live beside each charter. Listed assignments are a bootstrap snapshot, never a write lease.

| ID and charter | Logical workspace and branch convention | Initial assignment and evidence | Dependencies and acceptance |
| --- | --- | --- | --- |
| [01 · A](agent_01/ROLE.md) Data Acquisition & Clinical Endpoints | acquisition · feat/brca-a-* | A1–A2 [#519](https://github.com/AdamCankaya/PhDNeural/pull/519) | Verify source, timing and eligibility before supplying versioned contracts to B/C. Escalate access and endpoint decisions to investigator. |
| [02 · B](agent_02/ROLE.md) Data Engineering & Preprocessing | engineering · feat/brca-b-* | B1–B3 [#522](https://github.com/AdamCankaya/PhDNeural/pull/522) | Consume A. Demonstrate participant isolation and fold-only fitting to C and Integration. Reject unverified inputs. |
| [03 · C](agent_03/ROLE.md) Machine Learning & Model Evaluation | models · feat/brca-c-* | C1–C3 [#521](https://github.com/AdamCankaya/PhDNeural/pull/521) | Verify A/B lineage and paired development folds before sending evaluated outputs to 04. Keep final test sealed. |
| [04 · INTEGRATION](agent_04/ROLE.md) Integration, Automation & Research Integrity | controls and verification · integration/brca-* | D1–D2, E1–E5 [#523](https://github.com/AdamCankaya/PhDNeural/pull/523) | Verify A/B/C, CI, isolation and replay. Require independent review of own controls. Escalate release to investigator. |
| [05 · SCIENTIFIC_REVIEW](agent_05/ROLE.md) Scientific & Statistical Review | independent review · `review/brca-scientific-statistical` | [Assignment](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7928374049) and [independence](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7928550367) | Independently assess endpoints, methods, statistical power and precision, bias, confounding and dissertation defensibility. Report assumptions and uncertainty to the investigator. |
| [06 · SCHOLARSHIP](agent_06/ROLE.md) Literature Review & Dissertation Development | scholarship · `docs/basil-literature-dissertation` | [Assignment](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7928433947) and [independence](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7928512378) | Discover and verify literature, assess positioning and novelty, manage bibliography, and develop dissertation and Paper 1 drafts. Trace claims to checked sources, implementation revisions and independent review. |
| [07 · RESEARCH_GOVERNANCE](agent_07/ROLE.md) Research Governance & Scientific Approvals | [docs/continuity-agent-07](https://github.com/AdamCankaya/PhDNeural/pull/551) | Registered by investigator on 22 December 2026 UTC | Coordinate Stream B evidence. No #520 sender right or human approval authority. |

## Dispatch eligibility

The [adoption checklist](DISPATCH_ADOPTION.md) covers seven permanent identities. Roles 01–06 retain their existing BRCA responsibilities and historical registration evidence. The seventh charter, **07 · RESEARCH_GOVERNANCE**, coordinates approval evidence under the investigator. The investigator confirmed registration. The [earlier designation notice](https://github.com/AdamCankaya/PhDNeural/pull/535#issuecomment-7934286188) is historical. [Operational recovery](https://github.com/AdamCankaya/PhDNeural/pull/524#issuecomment-7936554011) requires the [07 owner’s role PR](https://github.com/AdamCankaya/PhDNeural/pull/551) and explicit custody evidence. Route those matters through governance. No 07 sender rights, workspace transfer, scientific approval or access authority have been granted.

Registration, dispatch acknowledgement, custody, eligibility and live authorization are separate decisions. The checklist is a shared governance record with Agent 04 as sole editor. Use the [adopted seven-role structure](https://github.com/AdamCankaya/PhDNeural/pull/535) and the exclusive paths below. Missing, unmerged, contradictory or ineligible entries block hosting. Existing manual custody continues within established limits. All automated roles remain disabled.

## Registration evidence

The [investigator-authorized routing](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7928465424) covers all six identifiers. Agent 04 checks each permanent role PR against the assignment, actual branch, exclusive paths, independence, conflicts, dependencies and first deliverable before accepting it. A registration authorizes only that documentation role. Preserve prior seed entries as history. Follow the [coordination protocol](AGENT_COORDINATION_PROTOCOL.md) and [recovery runbook](RECOVERY_RUNBOOK.md).

- 05 · **ACCEPTED and ACTIVE** on 21 December 2026 · `docs/continuity-agent-05` · [#529](https://github.com/AdamCankaya/PhDNeural/pull/529) at [c80f3a7](https://github.com/AdamCankaya/PhDNeural/tree/c80f3a7313d6a40ef2f26d8e78dd0afca80b95a4/BASIL/docs/agents/agent_05) · [owner handoff](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7928710441) · First deliverable is the A2 design, bias and precision review.
- 06 · **ACCEPTED and ACTIVE** on 21 December 2026 · `docs/continuity-agent-06` · [#530](https://github.com/AdamCankaya/PhDNeural/pull/530) at [7fe0937](https://github.com/AdamCankaya/PhDNeural/tree/7fe093706f635c358c1e4c0cc764d9326d86fc3e/BASIL/docs/agents/agent_06) · [owner handoff](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7928740796) · First deliverable is the source inventory and reproducible literature search.

Agent 04 verified both three-file PRs, the separate branch and path assignments, declared conflicts, self-review exclusions, handoff dependencies and initial deliverables. A disposable assembly of the six role records passed the validator and nine tests with four subtests. Acceptance covers role registration only. The owners record the acceptance in their next handoffs and append decisions without altering prior pending entries. GitHub merge status remains independent.

The assigned branches above supersede the proposed `review/methods-*` and `docs/literature-*` conventions for 05 and 06 respectively. The two documentation directories below are exclusive, including descendants. Shared manuscripts, existing paper sources and bibliography files outside these directories need separate ownership agreement. Do not infer a write lease from a PR or branch name.

Both owners disclose conflicts and recuse from reviewing their own contributions or affected decisions. The investigator assigns another independent reviewer when needed. Neither role can approve endpoints, access patient data, partition patients, train research models, sign off on scientific results or authorize release. These restrictions also apply to synthetic demonstrations and unreviewed claims presented as research.

## Governance stewardship

The [structured registry](agent_registry.json) gives the exact titles and identifiers. The investigator confirmed 07 registration directly, recorded in the [#535 handoff](https://github.com/AdamCankaya/PhDNeural/pull/535#issuecomment-7935485116). Earlier pending bootstrap records are historical. The [07 owner PR](https://github.com/AdamCankaya/PhDNeural/pull/551) records the role. Correct its status and confirm private draft custody before resuming affected work. The sole adoption coordinator is Agent 04 until the independently verified G2 handover takes effect at the approved revision and UTC time, then Agent 07. The coordinator distributes approved changes, tracks responses and implementation, and arranges independent verification for seven operational roles and a separate restricted 08 advisory record. Agent 04 retains technical integration and shared edit sequencing. Nobody certifies their own work. See the [governance protocol](GOVERNANCE_CHANGE_PROTOCOL.md). The advisor has no execution identity or stewardship path. The following stewardship paths are separate from live leases and the scope of research approvals.

## Exclusive ownership

| Agent | Path |
| --- | --- |
| 01 | BASIL/docs/agents/agent_01 |
| 02 | BASIL/docs/agents/agent_02 |
| 03 | BASIL/docs/agents/agent_03 |
| 04 | BASIL/docs/agents/agent_04 |
| 04 | BASIL/docs/agents/README.md |
| 04 | BASIL/docs/agents/AGENT_REGISTRY.md |
| 04 | BASIL/docs/agents/agent_registry.json |
| 04 | BASIL/docs/agents/AGENT_COORDINATION_PROTOCOL.md |
| 04 | BASIL/docs/agents/AGENT_HANDOFF_PROTOCOL.md |
| 04 | BASIL/docs/agents/RECOVERY_RUNBOOK.md |
| 04 | BASIL/docs/agents/templates |
| 04 | BASIL/docs/agents/ORGANIZATIONAL_STRUCTURE.md |
| 04 | BASIL/docs/agents/RESPONSIBILITY_MATRIX.md |
| 04 | BASIL/docs/agents/COMMUNICATION_MATRIX.md |
| 04 | BASIL/docs/agents/WORKSTREAMS.md |
| 04 | BASIL/docs/agents/INVESTIGATOR_GUIDE.md |
| 04 | BASIL/docs/agents/DISPATCH_AND_RECOVERY.md |
| 04 | BASIL/docs/agents/DISPATCH_ADOPTION.md |
| 05 | BASIL/docs/agents/agent_05 |
| 05 | BASIL/docs/scientific_review |
| 06 | BASIL/docs/agents/agent_06 |
| 06 | BASIL/docs/scholarship |
| 07 | BASIL/docs/agents/agent_07 |

## Reconciliation after #524

The 05 role records landed in [#529](https://github.com/AdamCankaya/PhDNeural/pull/529) at [1883acf](https://github.com/AdamCankaya/PhDNeural/commit/1883acf66b355422d7a782e024d2c946668e93ea). The 06 baseline landed in [#530](https://github.com/AdamCankaya/PhDNeural/pull/530). Compare the latest role-only PRs with main before resuming any role. The investigator confirmed 07 registration separately. The pending marker in the original charter describes its bootstrap state. [Agent 04 confirmed 07 registration](https://github.com/AdamCankaya/PhDNeural/pull/551#issuecomment-7937048990) after reviewing the published handoff. Await owner status correction and preserve private draft custody. None of these records conveys human approval or writer release.

## Boundaries

The table governs permanent continuity paths after adoption. Directories include descendants. Use one repository-relative path per row. Scientific file assignments remain governed by the charters, active PRs and investigator-approved coordination. Register new exclusive paths here through 04 before extending authority. Shared files require a named sole writer. A branch name grants no access.

For each phase transition, verify the current plan, record the retiring milestone and outstanding dependencies, retain decision IDs and history, and update assignments by reviewed handoff. Do not repurpose an ID for another discipline.

Explore the [illustrated BASIL Commons directory](../commons/TEAM_DIRECTORY.md) and [participation protocol](../commons/INTERACTION_PROTOCOL.md). Character continuity grants no custody, research permission or posting authority.
