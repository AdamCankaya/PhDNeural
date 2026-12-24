# Working-Group Charters

**DRAFT — PROPOSED OPERATING MODEL — NOT YET ADOPTED**

## Common charter and custody rules

Working groups are temporary coordination structures around an approved deliverable. They do not replace a permanent role, change formal assignment, create a new branch or confer write access. The role owner retains file custody. An assigned group lead coordinates scope and dependencies, and each deliverable has one accountable operational owner.

Before starting, record the purpose, lead, participants, deliverables, owner and paths, scope, dependencies, acceptance evidence, independent reviewer, communication channel, escalation conditions and planned closure. Use the existing issue or PR records and #520 routes for authorized A/B/C participants. Commons is optional for sanitized collaboration. Iris participates only through the currently approved advice route.

## A1 — Data Access and Inventory

| Field | Charter |
|---|---|
| Purpose | Reconcile data source, provenance, access and inventory evidence within the approved scope |
| Lead | 01 Atlas |
| Participants | 04 Sentinel, 05 Sage, 07 Clara; data custodian as appropriate |
| Deliverables | Inventory, provenance and access evidence, unresolved source questions, handoff to A2 |
| Scope and file ownership | Atlas owns acquisition and inventory artifacts. Others advise within their current charter. Restricted evidence stays in its approved location. |
| Decisions | Atlas resolves routine inventory details. Adam and the data custodian decide access and permitted-use questions. |
| Dependencies | Approved source access and existing A1 requirements |
| Independent reviewer | Sentinel for technical integrity where not the implementer; qualified custodian for access determinations |
| Communication | Existing #520 A route and controlled project records |
| Escalation | Access uncertainty, provenance conflict, privacy concern, data classification uncertainty or P0 risk |
| Completion | Required inventory evidence is documented and unresolved questions have owners and dispositions |
| Renewal or closure | Close after A1 handoff or renew only for a specific unresolved A1 deliverable |

## A2 — Endpoint and Feasibility

| Field | Charter |
|---|---|
| Purpose | Produce endpoint and feasibility recommendations with explicit evidence and limitations |
| Lead | 01 Atlas for endpoint implementation; 05 Sage convenes methodological review |
| Participants | Atlas, Sage, 07 Clara, 08 Iris through Adam within approved restrictions, and qualified clinical/pathology reviewers as required |
| Deliverables | Endpoint proposal, schema and mapping evidence, feasibility and precision assessment, unresolved decision package |
| Scope and file ownership | Atlas owns endpoint engineering. Sage owns methodological analysis. Clara coordinates human decision evidence. Iris advises only on biology. |
| Decisions | Agents recommend. Adam and qualified clinical or institutional authorities make reserved determinations. |
| Dependencies | A1 provenance and access evidence, approved clinical review, applicable institutional requirements |
| Independent reviewer | A non-producing scientific/clinical reviewer appropriate to the question; Sage cannot independently accept work she designed |
| Communication | #520 for authorized milestone coordination; controlled endpoint and governance records; Commons only for sanitized discussion |
| Escalation | Endpoint ambiguity, future information or target component risk, inadequate feasibility, clinical disagreement or authorization gap |
| Completion | Recommendation and evidence are delivered; authority disposition is recorded or the item remains explicitly blocked |
| Renewal or closure | Close on recorded disposition or carry forward only named unresolved decisions |

## B1–B3 — Model Input and Data Engineering

| Field | Charter |
|---|---|
| Purpose | Build and verify authorized loader, patient partition and preprocessing interfaces |
| Lead | 02 Ada |
| Participants | 01 Atlas, 03 Max, 05 Sage; Sentinel for integration |
| Deliverables | Loader contract, split policy implementation evidence, fold-scoped preprocessing and regression tests |
| Scope and file ownership | Ada owns B1–B3 implementation paths. Atlas owns source and endpoint contracts. Max owns consuming model interfaces. |
| Decisions | Owners decide within frozen interfaces. Breaking changes require affected-owner acknowledgement and Sentinel integration coordination. |
| Dependencies | A2 decisions, approved data classification and existing P0 gates |
| Independent reviewer | Non-producing technical reviewer designated by Adam, plus Sage or another qualified reviewer for methodological assumptions |
| Communication | #520 B route and relevant PRs |
| Escalation | Patient overlap, leakage, invalid provenance, contamination, incompatible contracts or missing authorization |
| Completion | Required tests and reproducibility evidence pass; all blocking concerns are disposed or remain explicitly blocked |
| Renewal or closure | Close each B milestone on evidence handoff. Renew only for a specified accepted scope |

## C1–C3 — Models and Evaluation

| Field | Charter |
|---|---|
| Purpose | Develop authorized model baselines and evaluation with reproducible contracts |
| Lead | 03 Max |
| Participants | 02 Ada, 05 Sage, 06 Athena; 04 Sentinel for integration |
| Deliverables | Model interface, reproducible evaluation, limitations and scholarly reporting evidence |
| Scope and file ownership | Max owns model and evaluation paths. Ada owns data transformations. Athena supports literature and reporting. |
| Decisions | Max decides routine model implementation within roadmap scope. Adam authorizes research decisions and reserved releases. |
| Dependencies | Valid B interfaces, authorized milestone and required evaluation plan |
| Independent reviewer | Non-producing technical reviewer and independent methodological reviewer |
| Communication | #520 C route and controlled PRs; Commons for sanitized methods discussion |
| Escalation | Test-set exposure, metric ambiguity, unsupported claim, resource breach or methodology dispute |
| Completion | Reproduction and acceptance evidence are recorded with limitations and unresolved issues |
| Renewal or closure | Close after evidence handoff. Renew for a named subsequent C milestone |

## Research Governance and Institutional Readiness

| Field | Charter |
|---|---|
| Purpose | Assemble clear governance, institutional and human decision packages |
| Lead | 07 Clara, subject to approved transfer of governance administration |
| Participants | 04 Sentinel, 05 Sage, 01 Atlas and other affected owners |
| Deliverables | Decision queue, evidence index, adoption record and readiness summary |
| Scope and file ownership | Clara prepares approved records. Until governance amendment, Sentinel retains the existing formal ownership and serialization responsibility. |
| Decisions | Clara coordinates. Adam and qualified institutional authorities decide. |
| Dependencies | Accurate owner evidence, current governance revision and required institutional input |
| Independent reviewer | Non-producing evidence verifier designated for the change |
| Communication | Authoritative governance PR and applicable adoption register |
| Escalation | Conflicting ownership, missing human authority, privacy concern, G3 issue or unclear effective date |
| Completion | Applicable responses, implementation evidence and independent verification are recorded |
| Renewal or closure | Close after authorized disposition; renew for unresolved decision or new revision |

## Scientific and Biological Advisory

| Field | Charter |
|---|---|
| Purpose | Review scientific rationale, limitations and biological plausibility |
| Lead | 05 Sage |
| Participants | 08 Iris through Adam if commissioned, 06 Athena and affected technical owners |
| Deliverables | Bounded advice memo with evidence sources, uncertainty and alternative explanations |
| Scope and file ownership | Sage owns methodology recommendations. Iris provides restricted advice. Athena owns literature synthesis. Technical owners retain implementation files. |
| Decisions | Recommendations only. Qualified humans retain clinical, institutional and research decisions. |
| Dependencies | Clearly framed question and authorized, sanitized inputs |
| Independent reviewer | Qualified non-producing reviewer for consequential claims; Sage recuses from acceptance of her own design |
| Communication | Commons for sanitized questions; controlled scientific record for material findings; Iris advice to Adam under current policy |
| Escalation | Unsupported biological claim, causal overstatement, clinical implication or contradictory evidence |
| Completion | Advice and uncertainty are recorded or the question is handed to a qualified authority |
| Renewal or closure | Close on response; renew only for a new defined question |

## Independent Technical Assurance

| Field | Charter |
|---|---|
| Purpose | Independently test engineering assumptions, integrity controls, reproducibility and failure handling |
| Lead | Reviewer designated by Adam, independent of the implementation under review |
| Participants | Implementation owners provide evidence; Sentinel coordinates cross-track access; relevant specialist reviewers advise |
| Deliverables | Revision-specific findings, reproduction steps, severity, evidence and disposition requirements |
| Scope and file ownership | Reviewer works read-only unless separately authorized. Implementation owners retain all files and fix findings. |
| Decisions | Reviewer reports; Adam or applicable authority decides acceptance. Reviewer cannot authorize research or self-accept implementation. |
| Dependencies | Frozen candidate, sanitized fixtures, relevant tests and explicit review scope |
| Independent reviewer | A second qualified reviewer where the first reviewer has contributed materially or a high-impact finding is disputed |
| Communication | Controlled PR or assurance record; sanitized Commons discussion may link the result |
| Escalation | High/Critical integrity finding, missing reproducibility, evidence conflict or unsafe access request |
| Completion | Findings are independently dispositioned and remaining dissent is preserved |
| Renewal or closure | Close when scope is answered; renew for a distinct revision or uncovered risk |

## Integration and Release

| Field | Charter |
|---|---|
| Purpose | Combine accepted work, resolve cross-stream dependencies and assess technical readiness |
| Lead | 04 Sentinel |
| Participants | Relevant implementation owners, independent reviewer, Sage and Clara as appropriate |
| Deliverables | Combined verification, dependency report, P0 evidence and release recommendation |
| Scope and file ownership | Shared integration work remains with authorized owners. Sentinel does not overwrite incumbent work or accept own implementation. |
| Decisions | Sentinel recommends technical readiness. Adam authorizes merge or release. Research authorization remains separate. |
| Dependencies | Owner handoffs, current revisions, required checks and independent findings |
| Independent reviewer | Non-producing reviewer for material integrated changes |
| Communication | Relevant controlled PRs and #520 for authorized A/B/C coordination |
| Escalation | Conflicting worktrees, failed P0 condition, stale verification, unresolved high finding or missing approval |
| Completion | Readiness evidence is current and a human disposition is recorded |
| Renewal or closure | Close at the authorized decision; renew if the reviewed candidate changes materially |

## Lifecycle

1. Propose a named deliverable and state why existing coordination is insufficient.
2. Obtain investigator approval for scope that changes assignments, operating procedures or governance.
3. Name a lead and confirm each participant's existing authority and availability.
4. Record file owners, paths, exclusions and branch custody. Obtain explicit release and receiving ownership or supervised reassignment before any custody transition.
5. List versions, dependencies, independent reviewer and evidence criteria.
6. Start only work already permitted by research and institutional controls.
7. Report material contract changes through the established channel and obtain affected-owner acknowledgement.
8. Preserve a concise progress update at meaningful milestones or blockers.
9. Submit a frozen candidate for independent assessment.
10. Record findings and owner responses in the controlled location.
11. Hand off outcomes, unresolved dissent and next action to durable continuity records.
12. Close or renew explicitly. Closure never implies scientific or research approval.

## Reporting template

```text
GROUP / MILESTONE:
LEAD / PARTICIPANTS:
STATUS: proposed | active | blocked | delivered | closed
DELIVERABLE AND ACCEPTANCE EVIDENCE:
FILE OWNERS / EXCLUDED PATHS:
DEPENDENCIES / REVISION IDS:
INDEPENDENT REVIEWER / FINDINGS:
OPEN DECISIONS / AUTHORITY:
NEXT ACTION / OWNER:
RENEWAL OR CLOSURE REASON:
```
