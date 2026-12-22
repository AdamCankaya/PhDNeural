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
  E --- E1[01 — BASIL | Data Acquisition & Clinical Endpoints]
  E --- E2[02 — BASIL | Data Engineering & Preprocessing]
  E --- E3[03 — BASIL | Machine Learning & Model Evaluation]
  E --- E4[04 — BASIL | Integration, Automation & Research Integrity]
  S --- S1[01 — BASIL | Data Acquisition & Clinical Endpoints]
  S --- S3[03 — BASIL | Machine Learning & Model Evaluation]
  S --- S5[05 — BASIL | Scientific & Statistical Review]
  S --- S6[06 — BASIL | Literature Review & Dissertation Development]
  G --- G4[04 — BASIL | Integration, Automation & Research Integrity]
  G --- G5[05 — BASIL | Scientific & Statistical Review]
  G --- G7[07 — BASIL | Research Governance & Scientific Approvals]
  D --- D5[05 — BASIL | Scientific & Statistical Review]
  D --- D6[06 — BASIL | Literature Review & Dissertation Development]
  D --- D7[07 — BASIL | Research Governance & Scientific Approvals]
```

Text alternative: the investigator leads the project. Engineering is led by 04 with participants 01–04. Scientific Research is coordinated by 05 with 01, 03, 05 and 06. Research Governance is led by 07 with 04, 05 and 07. Dissertation Development is led by 06 with 05, 06 and 07.

## Investigator-facing coordination

- Agent 04 handles engineering progress, automation, technical blockers, integration and research integrity.
- Agent 07 handles research readiness, scientific decisions, institutional requirements and investigator action items.

These are coordination roles. Agent 04 cannot authorize scientific research, institutional approval or protected data access. Agent 07 coordinates and documents approvals but cannot grant clinical, institutional, ethical, supervisory or research authorization.

## Permanent roles

| ID | Permanent charter | Coordination identifier |
|---|---|---|
| 01 | [01 — BASIL \| Data Acquisition & Clinical Endpoints](agent_01/ROLE.md) | A |
| 02 | [02 — BASIL \| Data Engineering & Preprocessing](agent_02/ROLE.md) | B |
| 03 | [03 — BASIL \| Machine Learning & Model Evaluation](agent_03/ROLE.md) | C |
| 04 | [04 — BASIL \| Integration, Automation & Research Integrity](agent_04/ROLE.md) | INTEGRATION |
| 05 | [05 — BASIL \| Scientific & Statistical Review](agent_05/ROLE.md) | SCIENTIFIC_REVIEW |
| 06 | [06 — BASIL \| Literature Review & Dissertation Development](agent_06/ROLE.md) | SCHOLARSHIP |
| 07 | [07 — BASIL \| Research Governance & Scientific Approvals](agent_07/ROLE.md) | RESEARCH_GOVERNANCE |

The [structured registry](agent_registry.json) supplies these titles, dependencies and dashboard descriptions. The [guide](INVESTIGATOR_GUIDE.md) contains copy-ready titles. Read the [responsibility matrix](RESPONSIBILITY_MATRIX.md), [communication matrix](COMMUNICATION_MATRIX.md), [workstreams](WORKSTREAMS.md) and [dispatch and recovery guide](DISPATCH_AND_RECOVERY.md) together.

## Adoption and ownership

Use the [original register](AGENT_REGISTRY.md) and subsequent owner PRs to reconcile historical assignments. The seven-role model supersedes bootstrap labels for display. Do not infer a lease from a listed path. The 05 and 06 documentation acceptance recorded in [#532](https://github.com/AdamCankaya/PhDNeural/pull/532) is distinct from merging a PR. The additional paths are proposed stewardship boundaries until reconciled by 04. Agent 07 has a charter only. The investigator routes governance needs until registration.

Read [01](https://github.com/AdamCankaya/PhDNeural/pull/531), [02](https://github.com/AdamCankaya/PhDNeural/pull/526), [03](https://github.com/AdamCankaya/PhDNeural/pull/528), [04](https://github.com/AdamCankaya/PhDNeural/pull/525), [05](https://github.com/AdamCankaya/PhDNeural/pull/529) and [06](https://github.com/AdamCankaya/PhDNeural/pull/530) before adopting a role. Each owner reconciles current titles, handoff and dependencies on their own branch. Preserve every earlier decision and reconcile divergent implementation records individually. A new registration requires investigator assignment, conflict review, named workspace, first deliverable, boundaries and 04 confirmation.
