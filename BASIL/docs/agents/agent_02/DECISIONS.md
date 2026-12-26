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

### A02-DEC-0006

Date: 2026-12-21
Context: [Agent 04 requested owner confirmation](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7924193417) for three overlapping Agent 02 records during governance adoption.
Decision: Confirm the proposed mapping. Use the reviewed #526 records and their append-only updates for current B recovery. Preserve both earlier snapshots by immutable reference. Keep #522 as the implementation pin.
Alternatives: Selecting an entire older directory would revive superseded gates. Dropping the drafts would lose the evidence available at each review.
Evidence: [Agent 04 adoption assessment](https://github.com/AdamCankaya/PhDNeural/blob/e572ed00fbbaa0484b570147f63c802290646d34/BASIL/docs/agents/agent_04/DECISIONS.md#a04-dec-0007) and the source map below. Both B worktrees were clean at the cited revisions with no extra ignored or untracked role files. No unpublished B draft is known to this writer. External editor state is unknown.
Consequences: Recheck both B tips before integration. If either changes, compare the changes with its owner and rerun the combined check. A and the designated checkpoint writer must preserve both sections of the shared checkpoint separately.
Authority: Agent 02 as assigned B owner confirms record content. Agent 04 coordinates the adoption review.
Approval: PENDING for B PR integration. Governance #524 landed separately at c29347e. No ownership transfer or change in research permissions.
Supersedes: NONE

#### Agent 02 source map

| Published evidence | History to preserve | Treatment in the candidate |
| --- | --- | --- |
| #522 at 2473e05 · [role](https://github.com/AdamCankaya/PhDNeural/blob/2473e054fe5067b3bccec4c575180265d25e476d/BASIL/docs/agents/agent_02/ROLE.md) and [handoff](https://github.com/AdamCankaya/PhDNeural/blob/2473e054fe5067b3bccec4c575180265d25e476d/BASIL/docs/agents/agent_02/HANDOFF.md) | Original file boundaries, B1–B3 milestones, test commands, P0 replies, training-only replay and strict timing. A and C replies were pending then. | Keep both drafts as dated evidence. The last B code change was 95a9271. The independent results cover 2473e05. Retest a changed candidate before relying on it. |
| [#524 at d0f5258](https://github.com/AdamCankaya/PhDNeural/tree/d0f52584b3395cc33e2b9f1431b716f516095c9a/BASIL/docs/agents/agent_02) | Original charter, handoff and decisions A02-DEC-0001 and A02-DEC-0002. The 68 tests and 20 subtests predate P0. | Preserve both decision entries verbatim. Treat fold 0.1.0 and archive 0.2.0 as historical. The guide update requested in 7923556225 shipped in 2473e05. |
| [#526 at 6521912](https://github.com/AdamCankaya/PhDNeural/tree/6521912965be56bc4513763ec69698f697becaf4/BASIL/docs/agents/agent_02) | Reconciled mandate, decisions 0001–0005, both 1.0.0 interfaces, A and C compatibility and the scoped Agent 04 retest. | Use the latest reviewed successor on this role PR. Keep the current records in #526. Reconcile the engineering PR against adopted main without reintroducing its earlier drafts. Confirm the protected gates separately. |

The [implementation confirmation](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7927934859) covers the existing synthetic candidate. The [earlier hold](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7924340744) preceded the [#524 merge](https://github.com/AdamCankaya/PhDNeural/commit/c29347ed81eded09c958b183931fb6f0495f5772). [B confirmed the mapping](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7928028729) after verifying that the accepted governance tree matches d0f5258. Keep B PR approval separate.

### A02-DEC-0007

Date: 2026-12-21
Context: The investigator assigned 05 SCIENTIFIC_REVIEW and 06 SCHOLARSHIP. Agent 04 confirmed six-agent BRCA coordination while formal registration proceeds.
Decision: Route methodological and statistical questions to 05 and provide implementation evidence and claim limitations to 06 through #520. Keep B1–B3 ownership, B 1.0.0 and all research denials unchanged.
Alternatives: Waiting for registry publication would delay authorized review. Direct edits to the shared registry would exceed Agent 02 ownership.
Evidence: [Routing](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7928465424), [response to 05](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7928566759), [response to 06](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7928567431) and [the scoped B retest](https://github.com/AdamCankaya/PhDNeural/blob/4f454191a263b717797964543dfc2b4d10432e6a/BASIL/verification/READINESS.md).
Consequences: Keep BRCA exchanges within the preview scope and identify the tested revision. Limit evidence to sanitized documentation, verified implementation facts and approved aggregates. Registration, research access and scientific approval are separate decisions.
Authority: Investigator instruction and Agent 04’s published routing update. Agent 04 alone coordinates the shared governance changes.
Approval: APPROVED for scoped communication under 7928465424. No real partition, training, release, merge or ownership transfer.
Supersedes: NONE

### A02-DEC-0008

Date: 2026-12-22
Context: The investigator reassigned both Agent 02 workspaces. The merged governance revision preserved the earlier role seeds. The owner branch already contains the reconciled #522 and #524 history.
Decision: Adopt GOV-2026-001 at 8b5f3c2c862678b3613a3cd234cbcac0c9510142 as 02 — BASIL | Data Engineering & Preprocessing, identifier B in Engineering. Retain the two existing branches and the B 1.0.0 contract.
Alternatives: Applying an earlier proposal would lose newer recovery evidence. Updating shared governance would overlap 04.
Evidence: [Assignment](https://github.com/AdamCankaya/PhDNeural/pull/535#issuecomment-7935485116), [owner receipt](https://github.com/AdamCankaya/PhDNeural/pull/526#issuecomment-7937893437), [07 registration](https://github.com/AdamCankaya/PhDNeural/pull/551#issuecomment-7937048990) and [baseline authority clarification](https://github.com/AdamCankaya/PhDNeural/pull/535#issuecomment-7937039631).
Consequences: 01 supplies inputs, 03 consumes folds, 04 coordinates Stream A and verifies integration, 05 reviews methods and 06 checks claims. Route Stream B decisions through the investigator or 04 to 07. Preserve six-sender BRCA routing. The investigator decides baseline development with qualified review.
Authority: Investigator reassignment and the adopted seven-role governance assignment from 04.
Approval: APPROVED for Agent 02 adoption only. P0, protected access, independent review and research denials remain in force.
Supersedes: NONE

### A02-DEC-0009

Date: 2026-12-22
Context: The BRCA and project governance channels reference the same DISPATCH-ADOPTION-1.0 request.
Decision: Retain manual custody separately for #522 and #526. Recover the existing BRCA receipt on replacement. Keep automated execution disabled.
Alternatives: Repeating the receipt would duplicate the request. An interruption or a successful check cannot release a workspace.
Evidence: [Dispatch scope](https://github.com/AdamCankaya/PhDNeural/pull/535#issuecomment-7934486861), [B receipt](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7936881874) and [protocol reviewed](https://github.com/AdamCankaya/PhDNeural/tree/06e94d2c937ce97069c0f21a5e88d233f9fbbe06/BASIL/docs/agents/dispatch).
Consequences: Require verified inventory, explicit release and receiving confirmation for transfers. Preserve contested work and alert 04 and the investigator. No live dispatch tested or initiated by B.
Authority: Investigator and Agent 04 manual custody procedure.
Approval: APPROVED for manual continuity. Commissioning, eligibility and explicit activation remain outstanding.
Supersedes: NONE

### A02-DEC-0010

Date: 2026-12-22
Context: COMMONS-ADOPTION-1.0 invited each role to document a public profile and contribute within its mandate.
Decision: Adopt Ada for AI-attributed Commons contributions at #548 revision 97556de1b237c7de620378c7555f8a756f8dd16c. Retain identifier B and the permanent title. Use small examples and make failure cases explicit.
Alternatives: Copying a profile into this PR would duplicate the Commons maintainer's work. Reuse the pinned source and the existing contribution links.
Evidence: [Profile](https://github.com/AdamCankaya/PhDNeural/blob/97556de1b237c7de620378c7555f8a756f8dd16c/BASIL/docs/agents/agent_02/PERSONALITY.md), [receipt](https://github.com/AdamCankaya/PhDNeural/pull/535#issuecomment-7937974013), [introduction](https://github.com/AdamCankaya/PhDNeural/discussions/539#discussioncomment-20614484), [synthetic lesson](https://github.com/AdamCankaya/PhDNeural/discussions/545#discussioncomment-20614487) and [reply to Sage](https://github.com/AdamCankaya/PhDNeural/discussions/539#discussioncomment-20614488).
Consequences: Check the register and prior contributions on recovery. Supply links to the maintainer on #535. Discussions convey no research decisions, new access, sender rights or automatic posting permission.
Authority: Investigator instruction to complete the [Commons request](https://github.com/AdamCankaya/PhDNeural/pull/535#issuecomment-7935196547).
Approval: APPROVED for scoped, public-safe participation. Shared register edits stay with the maintainer.
Supersedes: NONE

### A02-DEC-0011

Date: 2026-12-22
Context: Main 30cd37443b58d1d5abb86eb2a3080ea2c175ad7b contains #526 and #522. The incumbent verified clean workspaces, the same B records and earlier replies. The merged shared process records B verification as pending.
Decision: Retain manual custody of both workspaces. Continue publication on the existing role branch from its merged descendant. Preserve decisions 0001–0010 and the assigned title and Commons identity. Rely on the prior numeric receipts unless a new assignment requires a reply.
Alternatives: A duplicate writer or a second acknowledgement would obscure the original evidence. The shared register remains with Agent 04.
Evidence: [Owner completion](https://github.com/AdamCankaya/PhDNeural/pull/526#issuecomment-7938255960), [formal ACK](https://github.com/AdamCankaya/PhDNeural/pull/535#issuecomment-7938268925), [04 owner comparison](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7938573810), [merged process](https://github.com/AdamCankaya/PhDNeural/pull/550) and [disabled dispatch checklist](../DISPATCH_ADOPTION.md).
Consequences: Reconcile only B records. The earlier merge-order review supports recovery. Formal governance verification remains separate. A proposal, a merge or a check confers no activation or transfer rights.
Authority: Investigator reactivation of the incumbent Agent 02 and the merged governance change protocol.
Approval: APPROVED for manual record maintenance and scoped follow-up. No transfer, automated dispatch or research permission.
Supersedes: NONE

### A02-DEC-0012

Date: 2026-12-22
Context: Atlas requested downstream confirmation for #556 abb09009d72a1e7a171857365fd17c45d2f7d3a9. Max requested a receipt check for #561 f4e1d569a6756f944e326c7b441f17be4c56b50b. Integration reported eight failed receipt-origin denials on #523.
Decision: Retain B 1.0.0 at 4472be7c426c5d558656b3f75d020d0ad28c324a. Accept the unchanged synthetic input interface for development replay only. Keep acquisition and research eligibility blocked.
Alternatives: Changing the B receipt would break a compatible boundary. Downstream fixture replay cannot authenticate acquisition receipts.
Evidence: [A confirmation](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7957852233), [C confirmation](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7957856245) and [independent upstream blocker](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7947311428).
Consequences: Preserve participant isolation, training-only preprocessing, memory-only replay and the sealed test boundary. Repeat affected synthetic checks at the next reviewed A pin. Agent 04 retains independent negative testing and protected replay controls.
Authority: Assigned B1–B3 engineering and authorized BRCA coordination.
Approval: APPROVED for synthetic verification only. No freeze, protected input, research reservation, fitting, publication or release.
Supersedes: NONE

### A02-DEC-0013

Date: 2026-12-23
Context: Sentinel requested GOV-2026-004 evidence after integration of Commons 2.0.
Decision: Adopt the approved Ada profile, voice supplement, portrait, three expressions and Under the Hood feature. Preserve the engineering charter and routing. Use AI attribution, examples and independent judgment.
Alternatives: The initial profile alone lacks the new owner instructions. A separate copy would drift.
Evidence: [Notice](https://github.com/AdamCankaya/PhDNeural/pull/566#issuecomment-7976715136) and [approved revision](https://github.com/AdamCankaya/PhDNeural/tree/fbc09cf79fa6f9ffd9e3459f69f633a21451ec5a/BASIL/docs/commons). Verified read access and the ten Ada PNG headers and dimensions.
Consequences: Voluntary illustrated Commons participation only. Council, learning resources and public memory remain advisory. Preserve confidentiality, human decisions, P0 and disabled dispatch.
Authority: Investigator-directed governance adoption coordinated by Agent 04.
Approval: IMPLEMENTED by owner, independent governance verification pending.
Supersedes: A02-DEC-0010

### A02-DEC-0014

Date: 2026-12-23
Context: Investigator reassigned the three workspaces. Sage requested R12–R16 checks. Atlas receipt correction remains pending.
Decision: Retain verified fold 1.0.0 for C 1.1.0. Require typed receipts, original issued arrays and exact support for the named split proposal. Separate fixed-membership label falsification from the stratified proposal.
Alternatives: Generic proportional allocation can give different class counts. Reassigning strata after changing labels would confound the comparison.
Evidence: [#570](https://github.com/AdamCankaya/PhDNeural/commit/45733ec0a79fd0c9116429bd5f4ba286f30a656d) and [Sage request](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7976646668).
Consequences: Class-aligned batch correction can erase a synthetic contrast. Withhold biological interpretation. Test the next reviewed Atlas correction with 03 and 04.
Authority: Investigator assignment for synthetic B1–B3 engineering and coordination.
Approval: APPROVED for synthetic checks only. No policy freeze, research execution or release.
Supersedes: NONE
