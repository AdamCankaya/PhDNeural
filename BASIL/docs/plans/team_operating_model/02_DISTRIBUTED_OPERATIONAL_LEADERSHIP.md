# Distributed operational leadership

**DRAFT — PROPOSED OPERATING MODEL — NOT YET ADOPTED**

## Purpose

Distribute routine coordination to the permanent domain owners while retaining a clear integration owner and independent acceptance. Recommendations below require investigator approval and any applicable governance amendment. They do not alter active assignments or worktree custody.

## Sentinel responsibility inventory

Burden and dependency are qualitative planning assessments, not measured workload. Frequency is indicative.

| Responsibility | Present owner | Frequency | Burden / dependency | Recommendation | Authority and delay consequence |
|---|---|---|---|---|---|
| PR coordination | Individual owners with 04 | Per PR | Moderate / high | PR owner handles routine updates; 04 handles cross-track sequencing | Late evidence can delay integration |
| Merge management | 04 coordinates; Adam authorizes | Per eligible PR | High / high | Retain coordination with 04 and human authorization with Adam | Merge remains gated on independent review and checks |
| Integration testing | 04 | Per change/milestone | High / high | Retain combined verification | Cross-component failures can block release |
| Component verification | Owners and reviewers | Per change | Moderate / moderate | Domain owner supplies evidence; separate reviewer accepts | Self-acceptance risk |
| Combined verification | 04 | Per integration | High / high | Retain with 04, subject to independent review | Missing evidence blocks readiness recommendation |
| Release readiness | 04 recommends | Per release | High / high | Retain technical readiness recommendation | Adam decides merge/release; research approval remains separate |
| Agent assignment coordination | 04 and Adam | Event-driven | Moderate / high | Domain leads coordinate existing assignments; Adam controls changes | Custody collision risk |
| Governance distribution | 04 | Per governance revision | Moderate / high | Clara prepares distribution and impact summaries; 04 retains accountability until amendment | Missed notice delays adoption |
| Governance adoption tracking | 04 | Per response | High / high | Transfer record administration to Clara after G2 adoption | Cannot self-verify acceptance |
| Scientific review coordination | 04 and 05 | Per milestone | Moderate / moderate | Sage convenes methods review | Must recuse from accepting own design |
| Human decision coordination | 04 and 07 | Event-driven | Moderate / high | Clara consolidates investigator questions and evidence | Human determination can be delayed |
| Local blocker management | Domain owners and 04 | Event-driven | Moderate / moderate | Relevant domain owner resolves within scope | Unclear ownership prolongs blockers |
| Cross-team blocker management | 04 | Event-driven | High / high | Retain escalation and dependency arbitration | Critical path may stall |
| Specialist documentation | Domain owners | Per change | Moderate / moderate | Keep with accountable specialist | Outdated technical record risk |
| Shared documentation integration | 04 or specifically authorized owner | Per governance change | Moderate / high | Keep one serialization owner | Conflicting edits or records |
| Continuity record upkeep | Incumbent agent | Ongoing | Moderate / moderate | Each role maintains its own records | Handoff gaps risk lost context |
| Continuity verification | 04 | Per transition | Moderate / high | Retain custody and technical verification; Clara checks governance evidence | Incorrect recovery may collide with incumbent |
| Agent recovery | 04 and Adam | Exceptional | High / high | Retain technical recovery coordination; Adam resolves custody disputes | Affected writes stop until custody resolved |
| Commons administration | Authorized administrator and 04 | Event-driven | Moderate / high | Athena coordinates content; no platform privilege implied | Category or identity updates need authorization |
| Commons editorial and memory | Distributed, currently 04-heavy | Ongoing | Moderate / high | Delegate to Athena after approval | Useful knowledge may remain fragmented |
| Adversarial review coordination | PR owner and 04 | Per reviewed head | Moderate / moderate | PR owner requests review; 04 checks combined readiness | Duplicate runs consume Actions/API budget |
| Dependency tracking | 04 | Ongoing | High / high | Domain leads maintain local dependencies; 04 tracks cross-track items | Silent dependency can delay work |
| Roadmap reporting | 04 with owners | Milestone | Moderate / high | Owners report evidence; Clara may compile status; 04 verifies technical state | Misstated readiness risk |
| Shared automation and CI | 04 | Per change | High / high | Retain technical ownership | Workflow changes require explicit authorization |
| P0 integrity | 04 | Continuous | High / high | Retain shared-control accountability and fail-closed escalation | Any uncertainty holds affected activity |

## Proposed permanent responsibilities

| Role | Leadership scope | Discretion within existing charter |
|---|---|---|
| 01 Atlas | Data acquisition, provenance, inventory, endpoint engineering and interfaces | Convene A1/A2 data coordination and resolve routine source discrepancies |
| 02 Ada | Data loaders, patient partitions, preprocessing and B interfaces | Coordinate B contracts and implementation readiness |
| 03 Max | Model implementation, NAS, evaluation and C interfaces | Coordinate model comparison and reproducibility within authorized scope |
| 04 Sentinel | Combined integration, shared controls, P0 integrity, merge sequencing and recovery | Resolve integration dependencies and issue technical readiness recommendations |
| 05 Sage | Scientific methods and statistical assessment | Convene methodology discussions and record recommendations, including uncertainty |
| 06 Athena | Literature, dissertation, scholarship and Commons knowledge curation | Coordinate Journal Club, reusable lessons and evidence summaries |
| 07 Clara | Governance evidence administration and investigator decision coordination | Maintain approved registers and consolidate decision packages after adoption |
| 08 Iris | Restricted biological interpretation | Advise Adam within the approved advisory scope; no operational ownership or posting until separately commissioned |

These proposals preserve Atlas's, Ada's, Max's, Sage's and Athena's accepted specialties. Max remains the model/NAS lead. Athena's scholarship charter does not make her an independent engineering reviewer. Iris is not an operational writer in the accepted registry.

## Disposition of concentrated responsibilities

**Remain with Sentinel:** cross-workstream integration, combined verification, P0 integrity coordination, release-readiness recommendation, merge sequencing, shared technical controls, technical recovery coordination and cross-team dependency escalation.

**Transfer after approved governance change:** governance distribution and adoption register administration to Clara; Commons editorial coordination and knowledge curation to Athena; routine A1/A2, B and C coordination to their domain leads; PR review tracking to each PR owner.

**Shared consultation:** Sage coordinates scientific review with independent recusal; Iris advises through the approved channel; Clara coordinates qualified human decision evidence; owners consult adjacent roles on interfaces.

**Reserved to Adam and qualified authorities:** role and custody reassignment, governance approval, merge authorization, research authorization, clinical and institutional determinations, and publication approval.

## Decision rights and escalation

| Decision | Independent resolution | Escalate when |
|---|---|---|
| Reversible local implementation | File owner, within charter and accepted interface | Crosses file ownership, changes a contract, or affects safety |
| Routine milestone sequencing | Working-group lead, within approved scope | Requires reassignment or changes milestone scope |
| Interface details | Affected technical owners by direct authorized consultation | Breaking change or unresolved disagreement, then 04 |
| Scientific method recommendation | Sage and relevant specialists | Material uncertainty or qualification needed, then Adam/qualified reviewer |
| Biological interpretation | Iris advises Adam within restrictions | Claim affects clinical or institutional decisions, then qualified authority |
| Assurance finding | Independent non-producing reviewer reports evidence | Material unresolved concern, then Adam; affected activity remains held |
| Governance record administration | Clara, only after approved delegation | Policy or authority change, then Adam under G2/G3 process |
| Integration readiness | Sentinel records technical recommendation | Any P0, independent, or human gate remains outstanding |
| Research, merge, institutional or publication decision | No agent authorization | Adam or applicable qualified authority decides |

Routine peer communication uses existing authorized routes. Preserve #520 sender and reply rules. Any expanded formal communication or ownership requires a governance amendment and affected-role evidence. GitHub write confirmation remains required where specified.

## Continuity and temporary coverage

1. The incumbent updates handoff and decision records with assignments, dependencies, reviews and custody.
2. Domain owners continue only work already within their authorized scope.
3. Clara may compile administrative status after explicit delegation; she cannot assume technical or workspace custody.
4. Adam designates any temporary coordinator and defines its duration and scope.
5. Preserve unpublished work, branches, active processes and pending reviews.
6. Require explicit release, receiver confirmation or supervised reassignment before replacement writes.
7. If evidence or assurance is unavailable, hold the affected integration or release decision while unrelated authorized work continues.
8. On the incumbent's return, reconcile decisions and restore the original role without silently transferring authority.

No temporary coverage transfers merge, research, institutional or independent acceptance authority.
