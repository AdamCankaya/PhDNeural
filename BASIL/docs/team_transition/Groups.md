# Temporary BASIL working groups

**Status:** proposed for implementation under the investigator authorization. A group activates only for a bounded, approved deliverable. Research authorization, workspace custody, file ownership, #520 routing, P0 controls and human decisions remain unchanged.

## Common charter

Before activation, the sponsor records purpose, milestone, lead, participants and authority, deliverable, single accountable owner, owned paths, exclusions, dependencies, revision, independent non-producing reviewer, authorized channel, decisions reserved to humans, escalation conditions, acceptance evidence and closure/recovery steps. Leads coordinate only. Membership grants no access, custody, approval or research authority. Owners retain files. On interruption preserve current revision, branch/worktree, changes, queue, evidence and next action. Recovery requires explicit release and receiver confirmation or investigator-supervised reassignment, followed by rechecking the candidate and gates. Close on evidence handoff and disposition, or suspend with a named owner and next action. Never imply a research milestone is created by a working-group identifier.

The authorized shared editor should integrate the activation form into AGENT_HANDOFF_PROTOCOL.md and the interruption checks into RECOVERY_RUNBOOK.md after review. Each incumbent reconciles ROLE, HANDOFF, DECISIONS and checkpoint separately. At startup compare registry and exact revision, recover direct and ALL assignments plus blockers, check previous custody and identify the next safe action. Preserve unresolved dissent on closure.

## Charters

### A1 — Data Access and Inventory
Purpose: reconcile authorized source, provenance, access and inventory evidence. Lead: Atlas. Participants: affected owners, Sentinel for integration, Sage and Clara as relevant, custodian as needed. Deliverables: inventory, provenance/access evidence, unresolved questions and A2 handoff. Ownership: Atlas owns acquisition records; restricted evidence stays in authorized locations. Decisions: Atlas handles routine detail, Adam and custodians decide access/permitted use. Dependencies: authorized access and existing A1 controls. Reviewer: non-producing technical reviewer; custodian for access. Channel: authorized #520 A route and controlled records. Escalate provenance, privacy, classification, access or P0 uncertainty. Complete when evidence and dispositions are recorded. Close on A2 handoff; recover under common charter.

### A2 — Endpoint and Feasibility
Purpose: prepare endpoint and feasibility recommendations. Lead: Sage for methodological convening, Atlas for endpoint engineering. Participants: affected owners, Clara, Iris only through approved route, qualified clinical/pathology reviewers as needed. Deliverables: endpoint proposal, schema/mapping evidence, feasibility and precision assessment, decision package. Ownership: Atlas endpoint engineering, Sage methods, Clara decision evidence. Decisions: recommendations only; Adam and qualified authorities decide. Dependencies: A1 and required institutional/clinical input. Reviewer: non-producing qualified reviewer. Channel: authorized #520 and controlled records. Escalate ambiguity, future/target leakage, infeasibility or authority gaps. Complete on documented recommendation and authority disposition, otherwise remain blocked. Close on disposition; preserve unresolved decisions in recovery.

### B1–B3 — Model Development
Purpose: implement authorized data/model interfaces, partition and preprocessing. Lead: Ada. Participants: Atlas, Max, Sage, Sentinel for integration. Deliverables: loader/interface contracts, split policy evidence, fold-scoped preprocessing and tests. Ownership: Ada owns B paths; Atlas source/endpoint contracts; Max consuming interface. Decisions: owners within frozen interfaces; breaking changes require affected-owner acknowledgement and integration coordination. Dependencies: approved prior decisions and P0 gates. Reviewer: non-producing technical reviewer and qualified methods reviewer. Channel: authorized #520 B route and PR. Escalate overlap, leakage, provenance, contamination or incompatible contracts. Complete when tests/reproducibility evidence pass and blockers are dispositioned. Close per milestone; recover using common charter.

### C1–C3 — Evaluation
Purpose: develop authorized models and reproducible evaluation. Lead: Max. Participants: Ada, Sage, Athena, Sentinel as needed. Deliverables: model/evaluation interface, reproducibility, limitations and scholarly evidence. Ownership: Max model/evaluation; Ada transformations; Athena literature/reporting. Decisions: routine implementation within approved scope; reserved research/release decisions remain human. Dependencies: valid B contracts and authorized plan. Reviewer: non-producing technical and methodological reviewers. Channel: authorized #520 C route and controlled PRs. Escalate test exposure, metric ambiguity, unsupported claims, resource breaches or methods disagreement. Complete on reproduction and limitations evidence, leaving unresolved matters visible. Close per accepted milestone; recover under common charter.

### Research Governance and Institutional Readiness
Purpose: assemble governance, institutional and investigator decision evidence. Lead: Clara, effective only after formal governance transfer. Participants: affected owners, Sentinel for technical evidence. Deliverables: decision queue, evidence index, adoption record and readiness summary. Ownership: Clara prepares records; until transfer effective, incumbent governance owner retains formal responsibility. Decisions: Clara coordinates; Adam and qualified authorities decide. Dependencies: authoritative revision and source evidence. Reviewer: independent verifier. Channel: approved governance PR/register. Escalate conflicting ownership, absent authority, confidentiality or unclear effective date. Complete with separate delivery, acknowledgement, implementation and independent-verification evidence. Close on disposition; recover under common charter.

### Scientific and Biological Advisory
Purpose: assess scientific rationale, limitations and biological plausibility. Lead: Sage; Iris is restricted biological advisor. Participants: technical owners, Athena, Iris through authorized route. Deliverables: bounded advice with sources, uncertainty and alternatives. Ownership: Sage methods, Iris advisory input, Athena literature; implementers own code. Decisions: recommendations only. Dependencies: clear question and authorized sanitized inputs. Reviewer: qualified non-producer for consequential claims. Channel: approved Commons for sanitized matters and controlled records; Iris via current route. Escalate unsupported claims, causal overstatement or clinical implications. Complete when advice and limits are recorded or referred to authority. Close per question; recover under common charter.

### Scholarship and Knowledge Management
Purpose: organize existing knowledge and support scholarly collaboration. Lead: Athena. Participants: all roles within authority; Iris only via approved advisory route. Deliverables: curated references, discoverability improvements, lessons and research highlights. Ownership: Athena owns curation; source authors retain their records. Decisions: content organization only; publication and platform configuration require separate authorization. Dependencies: source verification and confidentiality review. Reviewer: source owner or qualified independent reviewer for consequential scholarly claims. Channel: existing authorized Commons categories and controlled records. Escalate confidential material, unsupported claims or publication/configuration request. Complete when references and provenance are traceable. Close when bounded curation task is handed off.

### Integration and Release
Purpose: integrate accepted work and report technical readiness. Lead: Sentinel. Participants: relevant owners, independent reviewer, Sage/Clara as relevant. Deliverables: combined verification, dependencies, P0 evidence and release recommendation. Ownership: shared integration files remain with authorized custodian. Decisions: readiness recommendation only; Adam retains merge/release decisions and research authorization remains separate. Dependencies: owner handoffs, current revisions, checks and reviews. Reviewer: non-producing reviewer. Channel: controlled PRs and authorized #520. Escalate P0 failure, custody conflict, stale evidence, high finding or missing approval. Complete when revision-specific evidence and human disposition are recorded. Recheck after candidate changes; close at disposition.

### Independent Assurance
Purpose: independently assess material deliverables. Lead: Adam-designated qualified non-producer. Participants: implementers provide evidence; Sentinel coordinates integration only. Deliverables: revision-specific findings, reproduction, severity and disposition needs. Ownership: read-only reviewer; implementers retain fixes. Decisions: reviewer reports; authorized human accepts. Dependencies: frozen candidate, synthetic fixtures and scoped review. Reviewer: second non-producer if conflict or disputed high-impact finding. Channel: controlled PR/assurance record. Escalate critical integrity, reproducibility or evidence concerns. Complete when findings are independently dispositioned and dissent retained. Close on scope; renew for materially changed revision.

## Reusable activation and recovery record

```text
GROUP / DELIVERABLE / MILESTONE:
STATUS: proposed | active | blocked | delivered | suspended | closed
LEAD / PARTICIPANTS / AUTHORITY:
ACCOUNTABLE OWNER / PATHS / EXCLUSIONS:
DEPENDENCIES / CANDIDATE REVISION:
INDEPENDENT REVIEWER / FINDINGS:
AUTHORIZED CHANNEL / OPEN HUMAN DECISION:
ACCEPTANCE EVIDENCE / NEXT ACTION / OWNER:
RECOVERY STATE / RELEASE / RECEIVER:
CLOSURE OR SUSPENSION REASON:
```
