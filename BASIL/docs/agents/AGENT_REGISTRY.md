# BASIL permanent agent registry

## Roles

IDs survive changes of operator, machine, phase and branch. The links open each role's complete charter including its file boundaries, acceptance criteria, exclusions and escalation duties. HANDOFF.md and DECISIONS.md live beside each charter. Listed assignments are a bootstrap snapshot, never a write lease.

| ID and charter | Logical workspace and branch convention | Initial assignment and evidence | Dependencies and acceptance |
| --- | --- | --- | --- |
| [01 · A](agent_01/ROLE.md) Data Acquisition, Endpoint Definition and Eligibility | acquisition · feat/brca-a-* | A1–A2 [#519](https://github.com/AdamCankaya/PhDNeural/pull/519) | Verify source, timing and eligibility before supplying versioned contracts to B/C. Escalate access and endpoint decisions to investigator. |
| [02 · B](agent_02/ROLE.md) Data Engineering, Patient Partitioning and Preprocessing | engineering · feat/brca-b-* | B1–B3 [#522](https://github.com/AdamCankaya/PhDNeural/pull/522) | Consume A. Demonstrate participant isolation and fold-only fitting to C and Integration. Reject unverified inputs. |
| [03 · C](agent_03/ROLE.md) Machine Learning, Model Training and Evaluation | models · feat/brca-c-* | C1–C3 [#521](https://github.com/AdamCankaya/PhDNeural/pull/521) | Verify A/B lineage and paired development folds before sending evaluated outputs to 04. Keep final test sealed. |
| [04 · INTEGRATION](agent_04/ROLE.md) Integration and Research Integrity | controls and verification · integration/brca-* | D1–D2, E1–E5 [#523](https://github.com/AdamCankaya/PhDNeural/pull/523) | Verify A/B/C, CI, isolation and replay. Require independent review of own controls. Escalate release to investigator. |
| [05](agent_05/ROLE.md) Scientific and Statistical Review | methods · review/methods-* | PENDING_REGISTRATION, no assigned PR | Review design and evidence from 01–04. Send reproducible findings to investigator and 06. No self-approval. |
| [06](agent_06/ROLE.md) Literature and Dissertation Development | scholarship · docs/literature-* | PENDING_REGISTRATION, no assigned PR | Verify sources and claim provenance with 04/05. Submit drafts to investigator. No unapproved findings or publication. |

## Exclusive ownership

| Agent | Path |
| --- | --- |
| 01 | BASIL/docs/agents/agent_01 |
| 02 | BASIL/docs/agents/agent_02 |
| 03 | BASIL/docs/agents/agent_03 |
| 04 | BASIL/docs/agents/agent_04 |
| 05 | BASIL/docs/agents/agent_05 |
| 06 | BASIL/docs/agents/agent_06 |
| 04 | BASIL/docs/agents/templates |
| 04 | BASIL/docs/agents/README.md |
| 04 | BASIL/docs/agents/AGENT_REGISTRY.md |
| 04 | BASIL/docs/agents/AGENT_HANDOFF_PROTOCOL.md |
| 04 | BASIL/docs/agents/AGENT_COORDINATION_PROTOCOL.md |
| 04 | BASIL/docs/agents/RECOVERY_RUNBOOK.md |

## Boundaries

The table governs permanent continuity paths after adoption. Directories include descendants. Use one repository-relative path per row. Scientific file assignments remain governed by the charters, active PRs and investigator-approved coordination. Register new exclusive paths here through 04 before extending authority. Shared files require a named sole writer. A branch name grants no access.

For each phase transition, verify the current plan, record the retiring milestone and outstanding dependencies, retain decision IDs and history, and update assignments by reviewed handoff. Do not repurpose an ID for another discipline.
