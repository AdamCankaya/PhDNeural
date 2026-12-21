# Agent B decisions

## Identity
Agent: 02

## Decisions

### A02-DEC-0001

Date: 2026-12-21
Context: The provisional endpoint changed while the loader and partition interface were under development.
Decision: Pin the A2 v1 mapping and split rules and constrain receipt replay to development.
Alternatives: Earlier overall stage bridge. Other alternatives undocumented.
Evidence: PR #522 at 66a5624, BASIL/docs/research/BRCA_B_PROGRESS.md.
Consequences: Revalidate parent lineage and isolation before accepting a new interface.
Authority: Agent B implementation record only.
Approval: Provisional engineering evidence. Scientific authorization unverified.
Supersedes: NONE

### A02-DEC-0002

Date: 2026-12-21
Context: P0 isolation and independent replay of fixture parents.
Decision: B 1.0.0 removes persistence and requires verified parent and typed fold evidence.
Alternatives: Earlier path-backed and unsigned interfaces.
Evidence: PR #522 at 95a9271 and #520 comments 7923527422 and 7923556225.
Consequences: Update older contract documentation and retest consumers. Preserve the A2 policy pin.
Authority: B contract publication.
Approval: Provisional engineering only. Independent acceptance pending.
Supersedes: NONE

### A02-DEC-0003

Date: 2026-12-21
Context: The provisional archived endpoint lacks some collection and treatment dates. The dated loader requires observed temporal evidence.
Decision: Replay verified A eligibility in a separate retrospective synthetic adapter. Retain missing procurement, separate receipt and treatment uncertainty. Reject prospective use and altered timing.
Alternatives: Extending the strict dated loader or inferring a collection date from receipt would weaken the time constraint.
Evidence: #520 comments 7904832808 and 7904858407, PR #522 at 95a9271 and the synthetic M1 regression cases.
Consequences: No clinical timing inference or real cohort eligibility follows. A and the investigator still own the endpoint-specific policy.
Authority: Agent 02 engineering scope under A timing guidance and the investigator's P0 instructions.
Approval: NOT REQUIRED for synthetic adapter isolation. Research approval remains pending.
Supersedes: NONE

### A02-DEC-0004

Date: 2026-12-21
Context: Governance #524 and the earlier B records in #522 overlap. The investigator requested adoption while preserving the engineering branch.
Decision: Reconcile the published role, history and current evidence on docs/continuity-agent-02 from main. Retain the two initial decisions and update these three records here. Preserve the earlier engineering history.
Alternatives: Importing shared governance into the engineering branch or replacing a complete earlier record would risk conflicts and lost history.
Evidence: #524 at d0f52584b3395cc33e2b9f1431b716f516095c9a, #522 at 2473e054fe5067b3bccec4c575180265d25e476d and #520 registration 7903911311.
Consequences: Agent 04 and 02 must reconcile the overlapping paths before integration. The reviewed continuity PR supplies the newer provisional role record until accepted.
Authority: Investigator assignment of this session as sole Agent B writer and instruction to adopt the published protocol.
Approval: APPROVED for role-specific record maintenance by the investigator on 2026-12-21. No research or merge authorization.
Supersedes: NONE

### A02-DEC-0005

Date: 2026-12-21
Context: Agents 01 and 03 confirmed compatibility. Agent 04 published the independent B retest against 2473e05.
Decision: Keep the reviewed B 1.0.0 interfaces and denials. Require new review before any persistence, source expansion or eligibility change.
Alternatives: Treating successful synthetic replay as authorization for protected inputs would exceed the evidence.
Evidence: #520 comments 7923758744, 7923819095, 7923857714 and 7923872272. See [the independent assessment](https://github.com/AdamCankaya/PhDNeural/blob/9b92d9bd33ad8dd571697f7e49c1ce139ddb5717/BASIL/verification/READINESS.md).
Consequences: H1 denial, H2 memory-only storage, H4 pinned replay and M1 fabricated timing passed within those limits. Clinical approval, trusted source validation, infrastructure and research authorization are unresolved.
Authority: Agent 04 documented the scoped result. Agent 02 retains engineering restrictions under the investigator's P0 mandate.
Approval: PENDING for research, training, real reservations and release.
Supersedes: NONE
