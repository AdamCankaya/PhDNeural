# Investigator guide

Use this guide to route questions to the permanent role responsible for the work. The investigator retains project leadership and scientific decisions, subject to supervisory, clinical and institutional authority. Contact Agent 04 for engineering progress and Agent 07 for research readiness and approval requirements.

Agent 07 is registered for governance coordination. Send an approved change once to Agent 04 for distribution, tracking and independent verification. Use the [organization and registry](ORGANIZATIONAL_STRUCTURE.md), [authority matrix](RESPONSIBILITY_MATRIX.md) and [communication routes](COMMUNICATION_MATRIX.md) to identify dependencies.

## Who to contact

| Need | Contact first | Include |
|---|---|---|
| Dataset acquisition problem | 01 | Source, access status, provenance and eligibility question |
| Clinical endpoint question | 01 | Proposed definition, timing and label mapping |
| Preprocessing error | 02 | Data contract, partition and reproducible error |
| Model training failure | 03, with 02 as needed | Input contract, run provenance and failure evidence |
| Statistical concern | 05 | Design, estimand, uncertainty and supporting evidence |
| Literature search | 06 | Research question, date range and evidence needs |
| Dissertation revision | 06 | Chapter, intended audience and verified source material |
| Ethics or institutional question | 07 | Proposed activity and determination needed |
| GitHub merge conflict | 04 | PR, conflicting paths and owner coordination status |
| Failed integration test | 04 | Command, test output and affected dependency |
| Inactive agent | 04 for technical reactivation, 07 for governance implications | Role ID, last handoff and blocked dependency |
| Lost session | Follow [recovery runbook](RECOVERY_RUNBOOK.md) | Permanent role ID and last verified checkpoint |
| Context-limit migration | Follow [handoff protocol](AGENT_HANDOFF_PROTOCOL.md) and [recovery runbook](RECOVERY_RUNBOOK.md) | Role ID, branch, HEAD, ownership and exact next action |
| Research authorization question | 07 | Decision package and missing evidence |
| Publication-readiness question | 06 for scholarly preparation, 05 for independent scientific review, 07 for governance requirements | Claims, evidence and intended venue |
| Complete project status request | 04 for engineering, 07 for research readiness, investigator for integrated project decisions | Desired date and scope |

Agents coordinate and document. Agent 04 cannot approve scientific research or grant institutional or protected-data access. Agent 07 cannot independently grant clinical, institutional, ethical, supervisory or research authorization. Agents are not human reviewers or academic authors.

## Copy-ready permanent session titles

- 01 — BASIL | Data Acquisition & Clinical Endpoints
- 02 — BASIL | Data Engineering & Preprocessing
- 03 — BASIL | Machine Learning & Model Evaluation
- 04 — BASIL | Integration, Automation & Research Integrity
- 05 — BASIL | Scientific & Statistical Review
- 06 — BASIL | Literature Review & Dissertation Development
- 07 — BASIL | Research Governance & Scientific Approvals

## Replacement-session prompt

```text
Recover permanent BASIL role 0N using BASIL/docs/agents/agent_registry.json, AGENT_REGISTRY.md and BASIL/docs/agents/agent_0N/{ROLE,HANDOFF,DECISIONS}.md. Read AGENTS.md, the coordination and handoff protocols, recovery runbook, checkpoint, applicable issues and PRs. Verify branch, worktree, HEAD, status, ownership, dependencies and any prior writer release before editing. Preserve decision history and sensitive information. Do not infer research authorization from this role or assignment. Report the exact next action, blockers and evidence to the role's coordinating agent.
```

Replace both instances of `0N` with the permanent two-digit role number.

## Restart or recover

Restarting an existing session resumes its current execution context. Recovering a permanent role in a new session requires re-reading the authoritative charter, handoff, decision history, checkpoint and active coordination records, then verifying workspace and ownership. A replacement session does not receive a write lease or research permissions automatically. Follow the [handoff protocol](AGENT_HANDOFF_PROTOCOL.md) and [recovery runbook](RECOVERY_RUNBOOK.md).

## Authority and escalation

```mermaid
flowchart TD
    I[Investigator] --> E[04: engineering, integration and integrity]
    I --> G[07: research readiness and governance]
    E --> R[Technical evidence and blockers]
    G --> D[Scientific and institutional decisions needed]
    D --> H[Appropriate human authority]
    H --> I
    R --> I
```

Text alternative: the investigator receives technical status from Agent 04 and research readiness from Agent 07. Agent 07 coordinates evidence and routes decisions to the appropriate human authority. The investigator remains accountable within applicable supervisory, clinical and institutional requirements.

Recover each role’s PERSONALITY.md alongside its charter and consult `BASIL/docs/commons/TEAM_DIRECTORY.md` and `BASIL/docs/commons/INTERACTION_PROTOCOL.md` at the approved revision. Identity grants no authority.

## 08 — Iris | Biological Expert Advisor

Use [the handoff](agent_08/HANDOFF.md) and [owner commissioning checklist](IRIS_GATEWAY.md). This eighth identity is an AI-assisted advisor. Start only with an approved public reading environment, no command or GitHub tools and no write custody. If that environment is unavailable, leave Iris inactive. Adam decides whether to commission the narrow Commons exception after review. No new operational role is created.
