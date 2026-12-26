# BASIL organizational structure

## Leadership and divisions

The investigator retains overall project leadership and scientific decision-making responsibility, subject to applicable supervisory, clinical and institutional authority. Divisions coordinate expertise and work. They do not independently approve another agent's work, bypass review or override the investigator.

```mermaid
flowchart TB
  I[Investigator<br/>overall project leadership]
  E[Engineering Division<br/>Lead Agent 04]
  S[Scientific Research Division<br/>Lead Agent 05]
  G[Research Governance Division<br/>Lead Agent 07]
  D[Dissertation Development Division<br/>Lead Agent 06]
  I --> E
  I --> S
  I --> G
  I --> D
  E --- ET["01 · 02 · 03 · 04"]
  S --- ST["01 · 03 · 05 · 06"]
  G --- GT["04 · 05 · 07"]
  D --- DT["05 · 06 · 07"]
```

Text alternative: the investigator leads the project. Engineering is led by 04 with participants 01–04. Scientific Research is coordinated by 05 with 01, 03, 05 and 06. Research Governance is led by 07 with 04, 05 and 07. Dissertation Development is led by 06 with 05, 06 and 07.

## Investigator-facing coordination

- Agent 04 handles engineering progress, automation, technical blockers, integration and research integrity.
- Agent 07 handles research readiness, scientific decisions, institutional requirements and investigator action items.

These are coordination roles. Agent 04 cannot authorize scientific research, institutional approval or protected data access. Agent 07 coordinates and documents approvals but cannot grant clinical, institutional, ethical, supervisory or research authorization.

## Permanent roles

| ID | Permanent charter | Coordination identifier | Divisions |
|---|---|---|---|
| 01 | [01 — BASIL \| Data Acquisition & Clinical Endpoints](agent_01/ROLE.md) | A | Engineering, Scientific Research |
| 02 | [02 — BASIL \| Data Engineering & Preprocessing](agent_02/ROLE.md) | B | Engineering |
| 03 | [03 — BASIL \| Machine Learning & Model Evaluation](agent_03/ROLE.md) | C | Engineering, Scientific Research |
| 04 | [04 — BASIL \| Integration, Automation & Research Integrity](agent_04/ROLE.md) | INTEGRATION | Engineering, Research Governance |
| 05 | [05 — BASIL \| Scientific & Statistical Review](agent_05/ROLE.md) | SCIENTIFIC_REVIEW | Scientific Research, Research Governance, Dissertation Development |
| 06 | [06 — BASIL \| Literature Review & Dissertation Development](agent_06/ROLE.md) | SCHOLARSHIP | Scientific Research, Dissertation Development |
| 07 | [07 — BASIL \| Research Governance & Scientific Approvals](agent_07/ROLE.md) | RESEARCH_GOVERNANCE | Research Governance, Dissertation Development |

The [structured registry](agent_registry.json) supplies these titles, dependencies and dashboard descriptions. The [guide](INVESTIGATOR_GUIDE.md) contains copy-ready titles. Read the [responsibility matrix](RESPONSIBILITY_MATRIX.md), [communication matrix](COMMUNICATION_MATRIX.md), [workstreams](WORKSTREAMS.md) and [dispatch and recovery guide](DISPATCH_AND_RECOVERY.md) together.

## Operating model and activation

One multidisciplinary team retains seven operational identities and a restricted biological advisor. Existing divisional leads retain their charters. Following approved G2 adoption, routine engineering questions go to Atlas for acquisition, Ada for model development and Max for evaluation. Sentinel resolves cross-workstream conflicts and integrates evidence. Sage leads methods, Athena curates scholarship and Commons content, Clara coordinates institutional readiness, and Iris advises through Adam only. No execution, credentials, repository writes, patient access or live posting for Iris. Reconcile #574 before further participation.

Governance adoption has one coordinator. Sentinel retains accountability until a versioned transfer records explicit release, Clara's receiving acknowledgement, independent verification and approved effective time. Clara then owns the recurring process. Technical integration stays with Sentinel. Require qualified non-producers for material acceptance. Activate temporary groups only for bounded deliverables using the [handoff record](AGENT_HANDOFF_PROTOCOL.md). Close or suspend them with the disposition and next owner.

## Adoption and ownership

Use the [original register](AGENT_REGISTRY.md) and subsequent owner PRs to reconcile historical assignments. The seven-role model supersedes bootstrap labels for display. Do not infer a lease from a listed path. The 05 and 06 documentation acceptance recorded in [#532](https://github.com/AdamCankaya/PhDNeural/pull/532) is distinct from merging a PR. The additional paths are proposed stewardship boundaries until reconciled by 04. The investigator confirmed 07 registration on 22 December 2026 UTC. Coordinate Stream B evidence with 07 on governance PRs. Confirm custody before writing. Decisions stay with qualified humans.

Read [01](https://github.com/AdamCankaya/PhDNeural/pull/531), [02](https://github.com/AdamCankaya/PhDNeural/pull/526), [03](https://github.com/AdamCankaya/PhDNeural/pull/528), [04](https://github.com/AdamCankaya/PhDNeural/pull/525), [05](https://github.com/AdamCankaya/PhDNeural/pull/529) and [06](https://github.com/AdamCankaya/PhDNeural/pull/530) before adopting a role. Each owner reconciles current titles, handoff and dependencies on their own branch. Preserve every earlier decision and reconcile divergent implementation records individually. A new registration requires investigator assignment, conflict review, named workspace, first deliverable, boundaries and 04 confirmation.
