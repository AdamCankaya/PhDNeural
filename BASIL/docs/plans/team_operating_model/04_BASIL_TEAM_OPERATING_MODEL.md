# BASIL Team Operating Model

**DRAFT — PROPOSED OPERATING MODEL — NOT YET ADOPTED**

## Purpose and status

This proposal describes how BASIL's multidisciplinary specialists can coordinate through temporary milestone groups while preserving permanent role charters, existing workspace custody, independent assessment and human authority. It does not itself commission a group, change a role, authorize research, alter GitHub permissions or enable automation.

The operating population comprises seven registered operational roles and Iris, an investigator-appointed restricted biological advisor whose separate governance proposal remains pending. Consult the [current-state assessment](01_CURRENT_STATE_ASSESSMENT.md), [responsibility and decision matrix](05_RESPONSIBILITY_AND_DECISION_MATRIX.md), [working-group charters](06_WORKING_GROUP_CHARTERS.md), and [communication and escalation model](07_COMMUNICATION_AND_ESCALATION.md).

## Organization

```mermaid
flowchart TB
    PI["Adam<br/>Principal Investigator"]
    EXT["Qualified authorities<br/>Clinical · Statistical · Institutional"]
    S["04 Sentinel<br/>Integration and research integrity"]
    G["07 Clara<br/>Governance administration"]
    M["05 Sage<br/>Scientific methodology"]
    L["06 Athena<br/>Scholarship and Commons knowledge"]
    I["08 Iris<br/>Restricted biological advisor"]
    Q["Designated independent reviewers<br/>Non-producing for assessed work"]
    subgraph Engineering["Research engineering"]
      A["01 Atlas<br/>Data acquisition and endpoints"]
      B["02 Ada<br/>Data engineering and preprocessing"]
      C["03 Max<br/>Models and evaluation"]
      A --- B
      B --- C
    end
    PI --> S
    PI --> G
    PI --> M
    PI --> L
    PI --> Engineering
    PI -. "Advice through Adam under current restrictions" .-> I
    PI --> Q
    EXT --- PI
    G --- EXT
    S --- Engineering
    M -. "Scientific challenge" .-> Engineering
    Q -. "Independent assessment" .-> Engineering
    Q -. "Independent assessment" .-> S
    L --- M
```

The lines indicate coordination and consultation. They do not create supervisory powers or transfer another role's worktree, branch or approval authority. Clara administers governance evidence only after the required approved change. Until then, current ownership remains in force.

## Permanent responsibilities

| Role | Operating responsibility | Boundary |
|---|---|---|
| 01 Atlas | Acquisition, provenance, inventory, eligibility and endpoints | Endpoint engineering does not constitute clinical approval |
| 02 Ada | Data interfaces, patient partitioning and preprocessing | Preserve current B-stream ownership |
| 03 Max | Model development, NAS, evaluation and reproducibility | Preserve current C-stream ownership and roadmap authorization |
| 04 Sentinel | Cross-stream integration, shared integrity controls, combined verification and release recommendation | Does not authorize research or accept its own implementation without independent review |
| 05 Sage | Scientific methodology and statistical recommendations | Recuse from independent acceptance of methods she designed |
| 06 Athena | Literature, dissertation, manuscript support and Commons knowledge curation | Does not inherit technical assurance responsibilities |
| 07 Clara | Governance administration, readiness evidence and human decision coordination | Does not grant institutional clearance or research authorization |
| 08 Iris | Restricted biological interpretation and advice | No operational ownership, repository access, #520 sender authority or live posting unless separately approved |

Sentinel retains integration and integrity responsibilities because they require cross-component knowledge. Routine domain coordination should be led by the relevant specialist. Sentinel arbitrates cross-group interface conflicts and maintains combined readiness evidence.

## Operating decisions

1. A domain owner makes routine, reversible technical decisions within an approved interface and assignment.
2. A working-group lead sequences work and reports dependencies. Membership does not imply file access, authority or custody transfer.
3. Affected owners agree interface changes. Sentinel coordinates cross-stream integration and records unresolved conflicts.
4. Sage provides scientific recommendations. Qualified human reviewers are engaged when the question requires their expertise.
5. Independent reviewers report findings without implementation ownership. An owner may respond with evidence, but cannot erase an unresolved finding by status change.
6. Clara prepares governance records and decision packages. Adam and applicable qualified authorities decide reserved matters.
7. Merge approval, research authorization, institutional determinations and publication approval remain with their designated humans.
8. Unresolved scientific uncertainty may remain documented. Unresolved material safety, authorization or integrity findings block the affected activity.

## Independent disagreement process

Record the claim, affected revision, practical consequence and evidence required. Invite a reasoned response from the implementation owner. Reproduce technical findings where feasible, assess alternative explanations and obtain a non-conflicted reviewer. Record the disposition, dissent and remaining uncertainty in the appropriate controlled record. Escalate consequential unresolved questions to Adam or the applicable qualified authority.

Sage may challenge methodological assumptions, Iris may advise on biological plausibility within her commissioned scope, Agent 06 may challenge literature claims, Clara may flag governance gaps, Sentinel may challenge integration readiness, and implementation owners may dispute findings with evidence. No consensus vote can override research restrictions, a P0 hold or required human approval.

## Temporary specialist participation

Use temporary specialists for bounded needs such as literature retrieval, documentation consistency, regression testing, evidence verification, statistical sensitivity assessment, workflow troubleshooting and independent code review. The sponsor must state the task, allowed paths, prohibited operations, expected handoff and non-producing reviewer. Read-only scope is the default. Temporary specialists receive no permanent identity, privileged access, custody or approval authority. End the assignment when its deliverable is accepted, its scope is withdrawn or its review finds an authorization boundary.

## Continuity

Role incumbents retain their current branches and unpublished work. A replacement session reads the role's current records and checkpoint, reports actual worktree and branch state, and obtains explicit release, receiving ownership or supervised reassignment before writing. Preserve pending numeric requests, dependencies, scientific dissent, review status and interrupted integration steps in the incumbent's handoff. If Sentinel is unavailable, Adam designates temporary coordination coverage. If assurance evidence is unavailable, hold the affected acceptance or release decision. Reconcile the temporary record before restoring the original role holder.

## Safeguards and review

Maintain all five P0 conditions and the 18-item checklist in [#520](https://github.com/AdamCankaya/PhDNeural/issues/520), synthetic and patient-derived isolation, restricted data access, existing institutional requirements, current branch protections, Gemini review, required checks and explicit human merge approval. The operating model does not alter authorization status for A1, A2 or later milestones.

Review the model after a bounded sanitized shadow pilot. Measure whether responsibilities are clearer, handoffs are complete and independence is preserved. Suspend affected changes if custody, authorization or safety becomes ambiguous. Details and mitigations appear in the [risk assessment](10_RISK_AND_CONTROL_ASSESSMENT.md).
