# Agent A decisions

## Identity
Agent: 01

## Decisions

### A01-DEC-0001

Date: 2026-12-21
Context: Retrospective archived tumour characterization requires an explicit endpoint.
Decision: Use provisional AJCC 7 pN0 versus pN1–3 for synthetic interface work only.
Alternatives: Earlier overall stage definition v0.1.
Evidence: PR #519 at 2ba8906, BASIL/experiments/brca/endpoint.md.
Consequences: Reconcile B/C projection and obtain pathology review before any freeze.
Authority: Agent A implementation record only.
Approval: Provisional engineering evidence. Scientific authorization unverified.
Supersedes: NONE

Historical predecessor outside this log: v0.1 overall stage was superseded by v1.0.0. Preserve the original branch evidence.

### A01-DEC-0002

Date: 2026-12-21
Context: Reconciliation of the original A1–A2 assignment with the bootstrap record.
Decision: Retain the GDC 46.0 open clinical and primary STAR snapshot and the single-edition retrospective characterization proposal. Conditional go for review only.
Alternatives: Overall stage lacks support in stage IV. Pooling editions requires clinical harmonization. A requirement for pre-staging collection fails timing feasibility.
Evidence: [Scientific review and pending decisions](https://github.com/AdamCankaya/PhDNeural/blob/e1a445f42ed0246ea965e7bee926694a20c88b25/BASIL/experiments/brca/A2_SCIENTIFIC_REVIEW.md) and [A1 acceptance](https://github.com/AdamCankaya/PhDNeural/blob/e1a445f42ed0246ea965e7bee926694a20c88b25/BASIL/docs/data/brca_A1_acceptance.md).
Consequences: No automatic re-acquisition. Preserve private evidence and unknown dates. No prospective, prognostic or clinical utility claims. Obtain review of N0 variants, N1mi, treatment, timing, preservation and confounding.
Authority: Investigator selected this provisional direction for review. Agent 01 assessed feasibility without fitting.
Approval: PENDING formal scientific, statistical and institutional determinations.
Supersedes: NONE

### A01-DEC-0003

Date: 2026-12-21
Context: P0 H1 and H4 require source and label integrity. M1 distinguishes archival timing from prospective availability. M2 requires identical shared endpoint serialization.
Decision: Keep endpoint and provenance v1.0.0 unchanged. Add v1.0.0 audit and fixture parent verification, require the full shared digest and a separate archived_expression_readout projection. No dates inferred from receipt.
Alternatives: Reject self-asserted approval, unverified data flags, the compact digest in shared manifests and artificial timestamps.
Evidence: [Source binding at 496d097](https://github.com/AdamCankaya/PhDNeural/blob/496d0977d9a613bc5fee814301ecb5d38af1b911/BASIL/experiments/brca/SOURCE_BINDING.md) and [published contract](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7922725582).
Consequences: A verifies the complete original parent. B and C must independently reconstruct and check derivatives. Integration must verify isolation, permitted use, replay and the run gate.
Authority: Agent 01 within source scope under P0, with acknowledgements from B, C and Integration.
Approval: NOT REQUIRED for additive technical checks. The clinical projection and all research execution remain pending.
Supersedes: NONE

### A01-DEC-0004

Date: 2026-12-21
Context: Agent 01 continuity requested while governance PR #524 remains under review.
Decision: Apply the [published protocol](https://github.com/AdamCankaya/PhDNeural/tree/d0f52584b3395cc33e2b9f1431b716f516095c9a/BASIL/docs/agents) manually. Preserve the bootstrap decision and reconcile only Agent 01 records on docs/continuity-agent-01 from fresh main.
Alternatives: Merging the governance PR into the research branch or copying shared governance files would cross ownership boundaries.
Evidence: [PR #524](https://github.com/AdamCankaya/PhDNeural/pull/524) at d0f5258 and [PR #519](https://github.com/AdamCankaya/PhDNeural/pull/519) at e1a445f.
Consequences: Coordinate overlapping Agent 01 bootstrap paths with Agent 04 before merge. Reconcile both histories after adoption and preserve the separate acquisition workspace.
Authority: Investigator's continuity instruction for the existing Agent 01 assignment.
Approval: NOT REQUIRED for this role's documentation update. Merge and any transfer require separate authorization.
Supersedes: NONE

### A01-DEC-0005

Date: 2026-12-21
Context: B and C requested checks against their published 1.0.0 interfaces.
Decision: Acknowledge B archive and fold 1.0.0 and C verified fold and evaluation 1.0.0 for the tested synthetic path. B's former 0.2.0 archive and 0.1.0 fold are superseded.
Alternatives: Reject dated substitution and the old compact policy hash in shared evidence.
Evidence: [B compatibility](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7923758744) and [C identity](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7923763074) on A e1a445f, B 2473e05 and C 83e1271.
Consequences: Targeted fabricated checks cannot establish end-to-end P0 acceptance, independent private replay or host separation.
Authority: Agent 01 technical compatibility check only.
Approval: NOT REQUIRED for this offline check. All research permissions remain blocked.
Supersedes: NONE

### A01-DEC-0006

Date: 2026-12-21
Context: Governance #524 and role PR #527 introduced the same three Agent 01 paths. The separate acquisition PR #519 has a project checkpoint that will need its own reconciliation.
Decision: Adopt the merged governance charter and retain the role-specific responsibilities, review history and recovery evidence from #527. Preserve all original decision entries. Use the shared registry and protocols on main.
Alternatives: Retaining only the bootstrap loses current verification and retaining only the role draft leaves governance adoption pending.
Evidence: [Governance merge](https://github.com/AdamCankaya/PhDNeural/commit/c29347ed81eded09c958b183931fb6f0495f5772), [prior role record](https://github.com/AdamCankaya/PhDNeural/tree/4a72d3be9ca6d115e7e8bf8777297eae8bd46a12/BASIL/docs/agents/agent_01) and [owner confirmation](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7927969003).
Consequences: Agent 04 coordinates any later shared checkpoint resolution before #519. Preserve the research and governance sections and the other owners' separate histories. No scientific decision changed.
Authority: Investigator instructed Agent 01 to carry out the #524 then #527 merge sequence.
Approval: APPROVED for those two documentation PRs in the investigator session, recorded in the linked owner confirmation. No further merge, transfer or research permission follows.
Supersedes: A01-DEC-0004

### A01-DEC-0007

Date: 2026-12-22 UTC
Context: The investigator assigned permanent dispatch and reactivation to Agent 04. Agent 01 retains the existing A1-A2 assignment.
Decision: Maintain resumable records on #531. Keep automated execution inactive until Agent 04 publishes the procedure and confirms readiness and authorization. Apply the existing ownership and release controls meanwhile.
Alternatives: An independent launcher or assumed transfer risks duplicate writers and exceeds Agent 01 authority.
Evidence: [Ownership allocation](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7932991292), [A confirmation](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7933163879) and the [recovery runbook](../RECOVERY_RUNBOOK.md).
Consequences: The shared checkpoint assignment ended separately. No automatic access to private evidence, session history or unpublished changes. No scientific or implementation contract change.
Authority: Investigator direction to Agent 01 in this session.
Approval: Recordkeeping directed. Dispatch authorization pending. No writer transfer.
Supersedes: NONE

### A01-DEC-0008

Date: 2026-12-22 UTC
Context: GOV-2026-001 introduced the seven-role structure. Reviewed merged revision 8b5f3c2c862678b3613a3cd234cbcac0c9510142 against #531 at 419a3a9 and #519 at c64326d.
Decision: Adopt 01 — BASIL | Data Acquisition & Clinical Endpoints, identifier A, in Engineering and Scientific Research. Preserve A1–A2 and #519 custody. Coordinate technical evidence with 04, independent methods review with 05 and human decision requirements with 07 through governance.
Alternatives: Retaining only the legacy register obscures the seven-role routing. Replacing owner records with the proposal loses newer continuity evidence.
Evidence: [Merged revision](https://github.com/AdamCankaya/PhDNeural/commit/8b5f3c2c862678b3613a3cd234cbcac0c9510142), [assignment](https://github.com/AdamCankaya/PhDNeural/pull/535#issuecomment-7935485116), [human decision hold](https://github.com/AdamCankaya/PhDNeural/pull/535#issuecomment-7935758589) and [owner receipt](https://github.com/AdamCankaya/PhDNeural/pull/531#issuecomment-7936749823).
Consequences: Registration of 07 supersedes pending wording without granting #520 rights. Reject the human seat assigned to 05. Hold affected approvals. Coordinate any plan text with 05 and 07 first and require independent qualified statistical review. Preserve all five P0 conditions and 18 criteria.
Authority: Investigator-directed adoption coordinated by Agent 04. Human authorities retain all decisions.
Approval: Owner implementation for review. Independent verification pending. No transfer, automation, access, research, release or merge authority.
Supersedes: NONE

### A01-DEC-0009

Date: 2026-12-22 UTC
Context: The investigator resumed Atlas after the session boundary. #519 merged during the follow-up. Sage confirmed R1?R7 remain conditional or blocked.
Decision: Preserve the reviewed revision and continue on feat/brca-atlas-recovery from 1ed142a. Verify detached copy fidelity and offline replay with fabricated inputs only. Keep brca-recovery/1 separate from endpoint and source binding v1.0.0.
Alternatives: Reacquisition is unnecessary and outside scope. Reconstructing an audit after restore would lose the original reference.
Evidence: [Sentinel](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7945850198), [Sage](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7945812268) and [merged #519](https://github.com/AdamCankaya/PhDNeural/pull/519).
Consequences: Obtain fresh comparison on the follow-up SHA. Qualified humans decide scope, pathology, statistics and permitted use through the investigator and 07. No changes to the SAP or source pins.
Authority: Investigator-directed continuation and existing role ownership. Sentinel retains shared integration and checkpoint responsibility.
Approval: Engineering review only. No operational dispatch, protected replay, research partitioning, fit, release or merge authorized.
Supersedes: NONE

### A01-DEC-0010

Date: 2026-12-23 UTC
Context: The investigator applied GOV-2026-005 to all open issues and draft PRs. Atlas reviewed AGENTS.md at 9192b9cb571208dc140bb281dd6c20b14cfcdadc.
Decision: Adopt the Gemini review gate, GitHub MCP priority, three-round limit and human disposition. Record a blocker while the required tooling or review evidence is unavailable.
Alternatives: An ordinary CI pass or label cannot demonstrate review of a specific revision.
Evidence: [Notice](https://github.com/AdamCankaya/PhDNeural/pull/572#issuecomment-7978606798), [workflow handoff](https://github.com/AdamCankaya/PhDNeural/pull/572#issuecomment-7978704630) and [Atlas receipt failure](https://github.com/AdamCankaya/PhDNeural/pull/556#issuecomment-7975421543).
Consequences: Keep #556 blocked for correction and retest. Track #557 separately. No prior pass resolves the independent failure or the five P0 conditions.
Authority: Investigator-directed protocol adoption. Agent 04 coordinates review evidence. Adam retains the final merge decision.
Approval: Receipt only. No research, dispatch, workflow changes or merge authorized.
Supersedes: NONE

### A01-DEC-0011

Date: 2026-12-23 UTC
Context: Independent replay accepted eight invalid origins at abb0900. Review and repair remained within the synthetic Atlas boundary.
Decision: Patch STAR verification to 1.0.1. Check canonical origin and listing evidence before reading cached bytes. Refuse orphaned and substituted artifacts. Preserve the strict software comparison.
Alternatives: A self-reported origin or a fresh receipt generated from cached bytes cannot establish an acquisition history.
Evidence: [Fix](https://github.com/AdamCankaya/PhDNeural/commit/9aa79615fac5a21e0a1edcc88379a4e1fab69ccf), [review request](https://github.com/AdamCankaya/PhDNeural/pull/556#issuecomment-7979165613), [handoff](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7979175263).
Consequences: Existing evidence remains immutable. A changed assay software digest blocks silent replay. Require separately authorized verification, independent repinning and a Gemini verdict before disposition.
Authority: Agent 01 engineering only. Agent 04 verifies independently. Human authorities retain all decisions.
Approval: Pending. No release, research authorization, workflow change or merge.
Supersedes: NONE


### A01-DEC-0012
Date: 2026-12-25 UTC
Context: [A1-01](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8049692872) requested corrected evidence and the gate now covers documentation.
Decision: Preserve reviewed 9aa7961 and its independent synthetic result. Verify each PR head separately. MCP reads work. Comment creation returned 403. Only the specifically confirmed writes may use the authenticated fallback.
Alternatives: Repeating an unchanged review adds no source evidence. Protected replay requires separate authorization.
Evidence: [Technical handoff](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8050741202) and [factual briefing](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8050754291).
Consequences: No engineering promotion on main. Retain the draft, historical lineage, R8 and human holds.
Authority: Agent 01 for evidence only. Sentinel owns integration. Investigator and qualified reviewers retain decisions.
Approval: Publication of the scoped handoffs and continuity update authorized. No research, merge or release.
Supersedes: NONE


### A01-DEC-0013
Date: 2026-12-29 UTC
Context: A2 and upstream B1/B2 preparation after #556 and [final distribution](https://github.com/AdamCankaya/PhDNeural/pull/591#issuecomment-8130325981).
Decision: Retain retrospective scope and both existing schemas. Clarify historical evidence, reject duplicate synthetic participants and document the gap between archival and dated selection.
Alternatives: Imputing dates, using file order as a clock or quietly choosing a different sample is unsupported.
Evidence: Sprint base 717af58. See A2_READINESS.md, A2_FLOW.md and brca_B1_upstream.md on feat/atlas-a2-readiness. Effective instructions and log exclusion checked in the sprint checkout.
Consequences: A revised software hash requires independent integration. No change to source evidence. R8 and all human reviews remain pending.
Authority: Atlas owns upstream evidence. Ada owns loader and partition changes. Sentinel verifies integration.
Approval: No endpoint freeze, research operation, dispatch or release.
Supersedes: NONE

### A01-DEC-0014
Date: 2026-12-29 UTC
Context: Independent synthetic R12/R13 evidence and R19/R20 statistical review requested after #594 stabilized.
Decision: Keep #594 unchanged. Pin all three input revisions, including the test commit. Recommend both summaries by seed with pooled primary, descriptive same-fit sensitivity and joint bootstrap support.
Alternatives: An unpinned test or a single-record parent cannot reproduce full candidate ancestry. Marginal counts alone cannot establish joint support.
Evidence: #597 b51f11a2bfd24189a6103e3bd94c997886d50b3b, tests 4caa326, A 91b32d9 and B fe51533. See A2_VERIFICATION.md and STATISTICAL_ANALYSIS_PLAN.md draft 1.1.0.
Consequences: Request independent combined replay, named-policy B/C testing and qualified review. R8/R11 source verification remains separate.
Authority: Atlas owns the synthetic evidence and proposed estimands. Sentinel owns pin reconciliation. Qualified reviewers and investigator decide.
Approval: Pending. No research use, freeze, reservation, training, dispatch or release.
Supersedes: NONE

### A01-DEC-0015
Date: 2026-12-29 UTC
Context: R13 requires independent common inputs for both support boundaries without changing the dated B1 loader.
Decision: Bind six upstream IDs and ordered synthetic source and parent hashes per scenario. Keep four B1 identifiers. Do not infer dates or reuse receipts.
Alternatives: Extending B1 or borrowing the legacy parent would change the approved interface or misstate ancestry.
Evidence: #603 4786950c2c733be3a25a036c689baca8ae374e5f on 9b4a277. See R13_SOURCE.md v1.0.0, #520/8202651079, Ada 8202763819 and Sage 8202858439. Separate owner replay of #597 b51f11a over main passed R12 and 21 tests plus 8 subtests.
Consequences: Ada issues B receipts. Max verifies each independently. Sentinel reconciles pins and independent acceptance. Historical R19 interpretation superseded per 8202849638. R19/R20 reporting and human decisions remain open.
Authority: Adam assigned synthetic source and verification only to incumbent Atlas.
Approval: Pending. No research, training, dispatch or release.
Supersedes: NONE
