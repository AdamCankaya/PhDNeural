# Responsibility and decision matrix

**DRAFT — PROPOSED OPERATING MODEL — NOT YET ADOPTED**

## RACI definitions

**R** performs the activity. **A** is the single operational owner accountable for its completion. **C** provides substantive consultation. **I** receives the outcome. Human decision authority is shown separately where it is not the operational owner.

`PI` means Adam. `Q` means the applicable qualified human authority. `IR` means a designated independent, non-producing reviewer. Role numbers follow the current registry. Iris's advice is routed through Adam under her proposed restricted role.

## Proposed RACI

| Activity | R | A | C | I | Human authority / control |
|---|---|---|---|---|---|
| Research questions | 05 | PI | 01,03,06,08 | 04,07 | PI and supervisor determine scope |
| Data acquisition | 01 | 01 | 04,07,Q | 02,05 | PI, data custodian and access authority |
| Data governance evidence | 07 | 07 | 01,02,04,Q | PI | PI and institution approve |
| Data validation | 01,02 | 01 | 04,05 | 03 | PI for research use |
| Cohort construction | 01 | 01 | 02,05,07 | 03,04 | PI and qualified authority for eligibility |
| Biological interpretation | 08 via PI | PI | 05,06,Q | Relevant owners | Q for clinical conclusions |
| Endpoint engineering | 01 | 01 | 03,05,07,08,Q | 02,04 | Qualified clinical authority and PI approve endpoint |
| Endpoint selection and freeze | 01,05,07 | PI | Q,08 | 02,03,04 | PI and qualified clinical/statistical authority |
| Feature engineering | 02 | 02 | 01,03,05 | 04 | PI for research use |
| Patient partitioning | 02 | 02 | 01,05,07 | 03,04 | PI and qualified reviewer approve policy |
| Model implementation | 03 | 03 | 02,05 | 04 | PI authorization for research execution |
| Neural architecture search | 03 | 03 | 02,05,08 | PI,04 | Must be roadmap-authorized |
| Hyperparameter optimization | 03 | 03 | 02,05 | 04 | Must remain within approved budget and scope |
| Experimental design | 05 | 05 | 01,02,03,06,Q | PI,07 | PI and qualified statistical authority |
| Statistical analysis plan | 05 | 05 | 03,07,Q | PI,04 | Human statistical approval where required |
| Statistical computation | 03 | 03 | 05,Q | 04 | PI for research use |
| Model evaluation | 03 | 03 | 02,05 | 04 | PI; independent assessment required for acceptance |
| Reproducibility package | 03 | 03 | 01,02,04 | 05 | PI and independent reviewer |
| Independent technical verification | IR | PI | 04,implementation owner | 07 | Reviewer cannot accept own implementation |
| Independent scientific assessment | 05 or qualified independent reviewer | PI | 06,08 | 04,07 | PI and applicable supervisor/authority |
| Gemini adversarial review | PR owner coordinates | PR owner | 04,IR | PI | Current-head verdict and required labels/checks |
| Research integrity and P0 controls | 04 | 04 | 01,02,03,05,07,IR | PI | No agent can waive P0 or authorize research |
| Literature review | 06 | 06 | 05,08 | PI | Verified sources and evidence classes |
| Domain documentation | Domain owner | Domain owner | 06 | 04 | Human authorship and disclosure rules apply |
| Shared governance integration | 04 | 04 | 07,IR | All affected roles | Explicit investigator directive and G2/G3 process |
| Governance adoption administration | 07 after approved transfer | 07 after approved transfer | 04,IR | PI and affected roles | Until transfer is adopted, existing 04 accountability governs |
| Commons editorial coordination | 06 after approval | 06 after approval | 05,07 | All | Platform administration remains with authorized human |
| Agent continuity | Incumbent | Incumbent | 04,07 | PI as needed | Preserve role and custody protocol |
| Agent recovery coordination | 04 | PI | 07,incumbent | Affected owners | Explicit release or supervised reassignment |
| PR preparation and management | PR owner | PR owner | 04,IR | PI | GitHub writes require applicable confirmation |
| Merge coordination | 04 | 04 | Owners,IR | PI | Coordination is not merge authorization |
| Merge authorization | PI | PI | 04,IR | Owners | Explicit human approval and required checks |
| Technical release readiness | 04 | 04 | IR,05,07 | PI | Recommendation only; P0 gates remain binding |
| Research authorization | 07 prepares evidence | PI for project decision | Required Q,04,05 | Relevant owners | Applicable institutional/supervisory authority |
| Institutional clearance | 07 coordinates | Q | PI | Authorized recipients | Institution alone determines institutional clearance |
| Manuscript preparation | 06 | 06 | 05,domain owners | PI | Agents are not academic authors |
| Publication approval | PI | PI | Q and human authors | Relevant team | Human and institutional approvals as applicable |

Where the operational `A` is an agent, that assignment establishes ownership of preparing evidence or completing an approved task. It does not grant research, clinical, institutional, merge or publication authority.

## Decision-rights framework

| Decision class | Authorized resolution | Escalation trigger |
|---|---|---|
| Local technical choice | File owner within charter and approved interface | Data boundary, safety, validation or interface impact |
| Working-group sequencing | Lead within approved milestone and ownership | Reassignment, conflicting ownership, new scope or resource requirement |
| Cross-workstream integration | 04 coordinates and records recommendation | Unresolved blocker or any acceptance/release authority question |
| Scientific recommendation | 05 with relevant specialists | Unresolved uncertainty, disputed evidence or qualified review requirement |
| Independent assurance | IR reports findings without implementation-owner edits to conclusion | Material finding, disputed reproduction or safety concern |
| Governance administration | Clara only after approved delegation | Governance change, ambiguous authority or adoption failure |
| Merge | Adam authorizes after required checks and review evidence | Any failed check, changes-requested verdict or missing approval |
| Research | Adam and qualified authorities only | Any missing P0 condition or institutional requirement |
| Clinical/institutional determination | Applicable qualified authority | Always escalate from agent advice |
| Publication | PI and relevant human authorities | Any unresolved scientific, institutional or authorship issue |

## Independence and disagreement safeguards

Sage may challenge scientific methods, Iris may advise on biological plausibility within her restriction, IR may challenge engineering assumptions, Clara may identify governance and authorization gaps, Sentinel may challenge integrated readiness, and implementation owners may dispute any finding with evidence.

For a material disagreement, record the claim and affected revision, request the evidence, invite an owner response, reproduce the finding where feasible, document alternative explanations, obtain non-conflicted assessment, and preserve dissent in the controlled record. Adam or the applicable qualified authority makes reserved determinations. Do not force consensus where scientific uncertainty remains. A majority vote cannot clear P0, safety concerns, research restrictions or required human approval.

## Adoption and role-count handling

Current authoritative records register seven operational identities. This matrix's eighth specialist is the restricted Iris advisor described in open PR #574. Do not count Iris as a registered operational owner or require a standard #520 response until that role and a compliant evidence path are approved. Her advisory scope grants no file ownership, patient-data access, clinical authority or posting capability.

Changes to ownership, direct communication, governance adoption, acceptance or role identities require the applicable governance process, affected-role acknowledgements, implementation evidence and independent verification. All five mandatory #520 P0 conditions, research holds, branch protection, Gemini review, required checks and human merge approval continue to apply.
