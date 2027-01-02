# Responsibility and authority matrix

Responsible identifies the role doing the work. Coordinator organizes dependencies. Independent reviewer must not accept their own implementation. Human decision identifies the accountable person or authority. Stream identifiers refer to operational workstreams documented in [WORKSTREAMS.md](WORKSTREAMS.md).

| Activity | Responsible | Coordinator | Supporting agents | Independent reviewer | Human decision-maker | Stream | Required evidence | Approval restrictions |
|---|---|---|---|---|---|---|---|---|
| Permanent governance adoption | 04 | 04 | 01–07 by scope | Independent peer or read-only auditor | Investigator and applicable qualified authorities | A and B | Revision, impact, replies, implementation and independent evidence | No self-acceptance, clinical decision or change to research authority |
| Scientific research questions | 05 | 05 | 01,03,06 | Independent investigator-designated reviewer | Investigator and applicable supervisor | B | Question and rationale record | No agent independently authorizes study |
| Data acquisition | 01 | 04 | 07 | 05 | Investigator and data custodian | B | Provenance and access evidence | Access approval required |
| Clinical endpoint construction | 01 | 07 | 03,05 | 05 | Investigator and qualified clinical authority | B | Endpoint definition and mapping | Clinical/institutional decision required |
| Eligibility | 01 | 07 | 02,05 | 05 | Investigator and qualified clinical authority | B | Eligibility criteria and evidence | No self-approval |
| Data preprocessing | 02 | 04 | 01,03 | 05 | Investigator for research use | B | Versioned preprocessing and lineage | Training-only fit; leakage prevention |
| Patient partitioning | 02 | 07 | 01,03 | 05 | Investigator and qualified reviewer | B | Frozen patient-level partition policy | Protected final test remains reserved |
| Feature selection | 02 | 04 | 03,05 | 05 | Investigator for research analysis | B | Fold-scoped selection evidence | No held-out leakage |
| Baseline model development | 03 | 04 | 02 | 05 | Investigator | A | Code, config and provenance | Synthetic results are not research evidence |
| Neural architecture search | 03 | 04 | 02,05 | 05 | Investigator, when roadmap-authorized | A | Authorization and reproducible search record | Only when authorized by roadmap |
| Statistical evaluation | 03 | 05 | 02 | 05 independent of implementation | Investigator and statistical approver | B | Analysis output, uncertainty and provenance | No self-acceptance |
| Independent scientific review | 05 | 05 | 01,03,06 | Investigator-designated independent reviewer | Investigator and applicable supervisor | B | Review and disposition record | Does not substitute for qualified approval |
| Research integrity | 04 | 04 | 01,02,03,05,07 | Independent technical reviewer | Investigator | A | P0 evidence, audit and controls | 04 cannot authorize research |
| Synthetic contamination prevention | 04 | 04 | 02,03,05 | Independent technical reviewer | Investigator | A | Isolation tests and provenance | Synthetic data ineligible as research evidence |
| Literature review | 06 | 05 | 01,03 | Independent scholarly reviewer | Investigator and supervisor | B | Verified citations and synthesis | Distinguish evidence classes |
| Dissertation chapters | 06 | 06 | 05,07 | 05 | Investigator and supervisor | B | Draft and claim-to-evidence trace | Human authorship and review |
| Manuscript preparation | 06 | 06 | 01,03,05,07 | 05 | Investigator and supervisor | B | Draft, references and disclosures | AI agents are not academic authors |
| Statistical analysis plan | 05 | 07 | 01,02,03 | Independent statistical reviewer | Investigator and qualified statistical authority | B | Versioned plan and approval record | Approval by appropriate human |
| Institutional determination | 07 | 07 | 04,05 | Applicable institutional authority | Institutional authority | B | Written determination | 07 coordinates; cannot grant |
| Clinical reviewer coordination | 07 | 07 | 01,05 | Qualified clinical/pathology reviewer | Qualified clinical authority | B | Reviewer identity and documented assessment | Agent is not clinical reviewer |
| Protected-data verification coordination | 07 | 07 | 01,02,04 | Independent protected-data reviewer | Investigator and data custodian | B | Reviewer designation and verification evidence | No access without approval |
| Research authorization | 07 | 07 | 04,05 | Authorized institutional/supervisory reviewers | Authorized human decision-makers | B | Complete authorization evidence | Agent 07 cannot authorize |
| Technical release readiness | 04 | 04 | 01,02,03,05 | Independent technical reviewer | Investigator | A | CI, P0 and release checklist | Technical readiness is not research approval |
| GitHub Actions | 04 | 04 | 02,03 | Independent workflow reviewer | Investigator for policy changes | A | Workflow runs and configuration review | No unapproved unattended work |
| Automatic dispatch | 04 | 04 | All roles | Independent technical reviewer | Investigator authorization | A | End-to-end evidence and explicit authorization | Do not claim operational without verified enablement |
| Integration testing | 04 | 04 | 01,02,03 | Independent reviewer | Investigator | A | Combined test results | No self-acceptance |
| Workspace preservation | 04 | 04 | All roles | Independent recovery reviewer | Investigator for reassignment | A | Worktree inventory and recovery evidence | Respect owner release |
| Documentation governance | 04 | 04 | All roles | Independent documentation reviewer | Investigator for authority changes | A | Registry and link validation | Role definitions do not confer access |
| Independent reproduction coordination | 05 | 05 | 02,03,04 | Independent reproducer | Investigator | B | Reproduction record and versioned inputs | Use approved data only |
| Publication preparation | 06 | 06 | 05,07 | Independent scholarly reviewer | Investigator and supervisor | B | Claim verification and disclosure record | Publication eligibility requires human decision |
| Scientific approvals | 07 | 07 | 01,05 | Relevant qualified authority | Investigator and applicable institution | B | Documented approval evidence | Coordination does not grant approval |
| Final dissemination | 06 | 06 | 04,05,07 | Independent scientific and governance review | Investigator, supervisor and institution as applicable | B | Approved final artifact and release record | Disseminate only when authorized |

Under GOV-2027-001, effective only on verified merge, each of 01–07 owns the accuracy and transparent correction of their Commons contributions (`BASIL/docs/commons/COMMUNITY_GUIDELINES.md`). Athena (06) encourages accessible scholarship and discussion. Sentinel (04) maintains technical safeguards and verifies adoption. Sage (05) challenges unsupported inferences. Clara (07) advises on disclosure. Withhold uncertain material for Adam. No moderation rights follow. Adam alone controls his personal blog. Specific assistance requires his request and drafting never authorises publication.

Agent roles allocate work and preserve independent review. They do not confer clinical, ethical, institutional, supervisory, scientific or research authorization. Agent 04 coordinates engineering and technical readiness. Agent 07 coordinates research governance. The investigator retains project leadership subject to applicable authorities.

For protected verification and independent reproduction the responsible role coordinates evidence only. A designated independent reviewer carries out the check within documented authorization. Anyone involved in a contribution recuses from its acceptance. The investigator chooses an independent replacement.

## Decision boundaries

The [investigator confirmed the human decision seat](https://github.com/AdamCankaya/PhDNeural/pull/535#issuecomment-7937039631). The designation approves no model, analysis or research run. No agent can occupy that seat. Agent 03 retains implementation. Agent 05 reviews independently and recuses on conflict.

Agent 01 retains the acquisition, endpoint and feasibility records in [#519](https://github.com/AdamCankaya/PhDNeural/pull/519). Before drafting, 05 coordinates proposed statistical content with 01 and 07. Agent 07 coordinates evidence, a separate qualified reviewer checks the plan, and the investigator and qualified statistical authority decide. The matrix does not transfer file custody.

## Iris 08 advisory exception under review

Iris supplies public biological interpretation only. [Relationships](COMMUNICATION_MATRIX.md#advisory-route-proposed-for-08) do not alter decision seats. Agent 04 maintains the records and routes implementation. Agent 05 independently challenges methods, 06 checks publications, 07 coordinates human evidence. Adam retains decisions subject to qualified and institutional authority. No Iris execution, review vote, ownership, moderation or P0 exception.
