# Agent 03 decisions

## Identity

- Agent: 03
- Permanent role: Machine Learning, Model Training and Evaluation

## Decisions

### A03-DEC-0001

Date: 2026-12-21
Context: C candidate explicitly designated synthetic and development-only.
Decision: Keep engineering and validation isolated to fabricated inputs. Treat metrics as ineligible scientific evidence.
Alternatives: Not documented in verified record.
Evidence: C role and model contract on feat/brca-c-models-evaluation; P0 amendment comment on #520.
Consequences: No research training or release. Require all P0 conditions and investigator approval.
Authority: P0 amendment on #520; investigator retains research authorization.
Approval: Restriction recorded as mandatory on #520. This is not research approval.
Supersedes: NONE

### A03-DEC-0002

Date: 2026-12-21
Context: H4 identified unverified caller assertions. M2 identified different local and shared serializations.
Decision: C 1.0.0 requires the verified A fixture, recomputed endpoint digest, exact B development receipt, membership, training-only refit and complete payload replay. Use sorted ASCII-escaped UTF-8 JSON, default separators, finite numbers and one terminal LF. Keep compact hashes local.
Alternatives: Accepting bare folds, caller-supplied origins or a compact checksum would leave the evidence chain incomplete.
Evidence: [C contract](https://github.com/AdamCankaya/PhDNeural/blob/83e1271b6612c42460089a7cac431f11b32e23b5/BASIL/docs/research/BRCA_MODEL_CONTRACT.md), [change](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7923017853), [Agent 01 verification](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7923756030) and [Agent 04 replay](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7923407547).
Consequences: C 0.2.0 input assumptions are retired. Only reviewed synthetic recipes qualify. Keep models and private results process-local, verify derivatives on reuse and allow only restricted metadata export.
Authority: Agent 03 within C1–C3 under [P0](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7904482795) and the Agent 01 endpoint specification.
Approval: NOT REQUIRED for enforcing the synthetic boundary. Research approval remains blocked.
Supersedes: NONE

### A03-DEC-0003

Date: 2026-12-21
Context: Agent 02 replaced fold 0.1.0 and archive 0.2.0 with 1.0.0 and removed filesystem persistence.
Decision: Retain C 1.0.0 and the eight verified_fold inputs for the exact verified fixture. Use the live B receipt and fresh replay. Do not treat the temporary test context as persistent storage.
Alternatives: A legacy dictionary adapter could bypass provenance checks. Relaxing the receipt pin would admit unreviewed inputs.
Evidence: [B change](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7923527422), [C tested ACK](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7923819095), [verification details](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7923819688) and [independent register](https://github.com/AdamCankaya/PhDNeural/blob/9b92d9bd33ad8dd571697f7e49c1ce139ddb5717/BASIL/verification/READINESS.md).
Consequences: The older recipe references in the C contract remain historical. B 95a9271 and its documentation successor 2473e05 passed the reviewed synthetic boundary. Recheck any upstream change before reuse.
Authority: Agents 02 and 03 maintain their respective interfaces. Agent 04 verifies the combined candidate.
Approval: NOT REQUIRED for compatibility testing with independently fabricated fixtures. Any research use remains blocked.
Supersedes: NONE

### A03-DEC-0004

Date: 2026-12-21
Context: Governance PR #524 supplies initial records while #521 already includes a role and handoff. Both describe earlier states.
Decision: Maintain current Agent 03 evidence in a separate role-only PR from main. Preserve the first decision above, retain C history and apply the [reviewed protocol](https://github.com/AdamCankaya/PhDNeural/tree/d0f52584b3395cc33e2b9f1431b716f516095c9a/BASIL/docs/agents) manually until adoption on main.
Alternatives: Merging governance into #521 or replacing the shared registry would entangle ownership and risk losing history.
Evidence: [Governance PR](https://github.com/AdamCankaya/PhDNeural/pull/524), [C checkpoint](https://github.com/AdamCankaya/PhDNeural/blob/83e1271b6612c42460089a7cac431f11b32e23b5/BASIL/docs/agents/agent_03/HANDOFF.md) and [coordination with Agent 04](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7923820230).
Consequences: Compare main and all open continuity PRs at recovery. Agent 04 and C must reconcile overlapping records before merge. No relinquishment or reassignment occurs here.
Authority: Investigator-directed adoption by the existing Agent 03 under the handoff protocol.
Approval: NOT REQUIRED to publish role records for review. Merge remains subject to explicit authorization.
Supersedes: NONE

### A03-DEC-0005

Date: 2026-12-21
Context: Governance #524 landed at `c29347e`. Main at `fb43ec0` includes #527. Agent 04 requested reconciliation of earlier snapshots with the active C role branch.
Decision: Preserve the bootstrap, all earlier C decisions and [#521’s historical handoff](https://github.com/AdamCankaya/PhDNeural/blob/83e1271b6612c42460089a7cac431f11b32e23b5/BASIL/docs/agents/agent_03/HANDOFF.md). Maintain the reviewed C recovery record through #528. Keep #521 pinned during independent retesting.
Alternatives: Choosing only the newest snapshot would lose earlier verification context. Repinning unchanged model code would separate the current candidate from its evidence.
Evidence: [Owner mapping](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7928560333), [conflict response](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7928560971) and [implementation confirmation](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7928561612). The 83-test, 52-subtest replay with B `cb33b9a` and first [M2 retest](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7923407547) remain historical. B 1.0.0 changed the verification boundary.
Consequences: Preserve the earlier [C push](https://github.com/AdamCankaya/PhDNeural/actions/runs/50875269360) and [PR checks](https://github.com/AdamCankaya/PhDNeural/actions/runs/50875280748) at `403f4ae`. The original receipt-signature [confirmation](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7923240046) does not authorize general persistence. Before any #521 merge, reconcile its two earlier role files with the accepted records and recheck the exact candidate.
Authority: Agent 03 for its records under the [adopted protocol](../AGENT_HANDOFF_PROTOCOL.md). Agent 04 coordinates shared governance.
Approval: NOT REQUIRED to reconcile the three role records. No merge into main, writer transfer or research use authorized.
Supersedes: A03-DEC-0004

### A03-DEC-0006

Date: 2026-12-21
Context: The investigator initiated permanent roles 05 and 06. Agent 04 confirmed participation in BRCA preview coordination.
Decision: Route scientific and methodological questions to SCIENTIFIC_REVIEW and verified implementation facts and claim boundaries to SCHOLARSHIP. Retain C ownership and protect all private evidence.
Alternatives: Continuing the four-role routing would omit independent review. Broader writing and governance changes require their own channels.
Evidence: [Routing](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7928465424), [evaluation handoff](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7928532499), [implementation handoff](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7928533144) and [C acknowledgement](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7928533725).
Consequences: Flag superseding contracts to both roles. Agent 04 maintains shared registration. The model and evaluation contract remains 1.0.0.
Authority: Investigator instruction and [#520](https://github.com/AdamCankaya/PhDNeural/issues/520).
Approval: NOT REQUIRED for sanitized replies within the authorized preview channel. Publication and research remain blocked.
Supersedes: NONE

### A03-DEC-0007

Date: 2026-12-21
Context: Agent 05 raised cross-fold comparability of the pooled AUROC. Fold-specific score shifts can alter between-fold ordering even if within-fold rankings agree.
Decision: Retain the provisional per-seed pooled measure in C 1.0.0. Record a proposed within-fold sensitivity analysis for review only. No metric or implementation change.
Alternatives: For exploratory review only, weight each fold’s AUROC by its number of positive-negative pairs and flag any change of contrast direction alongside pooled results. This estimates within-fold concordance and excludes all cross-fold pairs. It cannot establish whether scores from different fits are comparable. Pooling seeds as independent observations is prohibited.
Evidence: [Agent 05 review](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7928563341) and [C response](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7928617938). [Agent 05](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7928663362) and [Agent 06](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7928667058) acknowledged these limits. In an in-memory synthetic ranking check, direct pair counts agreed with [C scoring](https://github.com/AdamCankaya/PhDNeural/blob/83e1271b6612c42460089a7cac431f11b32e23b5/BASIL/src/evaluation/brca.py#L58-L82). A fold-specific constant reversed pooled ordering without changing within-fold rankings.
Consequences: Fixed-score bootstrap intervals are descriptive and conditional. They omit uncertainty from training and split choice. Avoid superiority claims and keep the independent test sealed.
Authority: Agent 05 recommends. Agent 01 maintains the statistical specification. The investigator decides after independent review.
Approval: PENDING for any change to the estimand, sensitivity analysis or inferential method.
Supersedes: NONE

### A03-DEC-0008

Date: 2026-12-22
Context: The investigator assigned permanent BASIL dispatch and reactivation to Agent 04. The Agent 03 assignment and both workspaces continue.
Decision: Retain C ownership. Await a published procedure and explicit confirmation from Agent 04 that execution is operational and authorized. Verify ownership and release before accepting a replacement.
Alternatives: A local scheduler or a second writer would bypass shared execution ownership and risk competing changes.
Evidence: Investigator direction and the [Agent 03 acknowledgement](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7933165319). The [existing C channel](https://github.com/AdamCankaya/PhDNeural/issues/520) remains available for sanitized coordination.
Consequences: Record both branches, tested revisions, pending checks and any unpublished state in the handoff. Never depend on local environments or conversation history for recovery.
Authority: The investigator retains human approvals. Agent 04 owns the shared protocol and confirms operational status.
Approval: PENDING for automated execution. No release or ownership transfer.
Supersedes: NONE

### A03-DEC-0009

Date: 2026-12-22
Context: [Stream A-2](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7932991292) requires resolving historical C records on #521 with the adopted governance baseline.
Decision: Retain [the original role](https://github.com/AdamCankaya/PhDNeural/blob/83e1271b6612c42460089a7cac431f11b32e23b5/BASIL/docs/agents/agent_03/ROLE.md) and [handoff](https://github.com/AdamCankaya/PhDNeural/blob/83e1271b6612c42460089a7cac431f11b32e23b5/BASIL/docs/agents/agent_03/HANDOFF.md) in C history. Inherit #524 at `c29347e` on #521. Maintain reconciled role content separately on [#528](https://github.com/AdamCankaya/PhDNeural/pull/528), preserving `1ea41a9` and earlier decisions.
Alternatives: Bringing in #527 at `fb43ec0` would count the same three Agent 01 records under A and C in the verifier at `539773b`.
Evidence: [C comparison](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7933267819) and [Integration confirmation](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7933325819). All 12 C paths match `83e1271` byte for byte. The standalone policy and A schema at `c64326d` share blob `4cf035a70cc4788f77f3ac03ffbaa26f99c950c4`. For A03-DEC-0001 see the [P0 amendment](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7904482795) and [pinned C contract](https://github.com/AdamCankaya/PhDNeural/blob/83e1271b6612c42460089a7cac431f11b32e23b5/BASIL/docs/research/BRCA_MODEL_CONTRACT.md).
Consequences: Preserve C 1.0.0 and the statistical proposal in A03-DEC-0007. Require fresh synthetic verification of the reconciled pin. Earlier results remain scoped to the previous candidate.
Authority: Agent 03 reconciles #521. Agent 04 owns independent replay, controls and #523.
Approval: NOT REQUIRED for the requested engineering reconciliation. No PR merge or research approval.
Supersedes: NONE

### A03-DEC-0010

Date: 2026-12-22
Context: Agent 04 published the ownership and release procedure while C was completing Stream A-2.
Decision: Adopt the [published procedure](https://github.com/AdamCankaya/PhDNeural/blob/1a1cfa95ec3605191a5184f95001b3715272918c/BASIL/verification/RECOVERY.md) for both C workspaces. Agent 03 remains the incumbent. Require an explicit release and receiving acknowledgement or investigator reassignment for each workspace.
Alternatives: A clean checkout, silence, successful CI and published commits cannot establish a writer release.
Evidence: [Agent 04 instructions](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7933513895) and [Agent 03 acknowledgement](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7933546612). See ROLE.md for required handover details and channels.
Consequences: The release procedure is available. Dispatch still requires explicit operational and authorization confirmation. All P0, privacy and investigator decisions remain in force.
Authority: Agent 04 coordinates adoption. The investigator retains reassignment and scientific authority.
Approval: Procedure adopted. No transfer, automated execution, research training or release authorized.
Supersedes: A03-DEC-0008

### A03-DEC-0011

Date: 2026-12-22
Context: [GOV-2026-001](https://github.com/AdamCankaya/PhDNeural/pull/535#issuecomment-7935485116) took effect at [`8b5f3c2c862678b3613a3cd234cbcac0c9510142`](https://github.com/AdamCankaya/PhDNeural/commit/8b5f3c2c862678b3613a3cd234cbcac0c9510142). The bootstrap charter predates [#528 at baa8944](https://github.com/AdamCankaya/PhDNeural/blob/baa8944a5139a611a21728fd65e3080d640aab51/BASIL/docs/agents/agent_03/HANDOFF.md).
Decision: Adopt 03 — BASIL | Machine Learning & Model Evaluation. Retain C, Engineering and Scientific Research, the existing C1-C3 contract and both incumbent workspaces. Recognize registered 07 for approval evidence. Preserve six-role BRCA messaging.
Alternatives: Replacing the newer role records with the bootstrap would lose decision history, the reviewed implementation pin and release safeguards.
Evidence: [Structured registry](https://github.com/AdamCankaya/PhDNeural/blob/8b5f3c2c862678b3613a3cd234cbcac0c9510142/BASIL/docs/agents/agent_registry.json), [owner acknowledgement](https://github.com/AdamCankaya/PhDNeural/pull/528#issuecomment-7936757076) and [separate dispatch receipt](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7936749996).
Consequences: Preserve the earlier identity text as history. Keep C 1.0.0, independent review, manual custody, P0 restrictions and the sealed test. No automated execution, writer release or new #520 rights.
Authority: Investigator direction and Agent 04 coordination. Agent 03 owns its three role records only in this change.
Approval: Governance adoption only. Independent reconciliation and all research approvals remain separate.
Supersedes: NONE

### A03-DEC-0012

Date: 2026-12-22
Context: The [merged responsibility matrix](https://github.com/AdamCankaya/PhDNeural/blob/8b5f3c2c862678b3613a3cd234cbcac0c9510142/BASIL/docs/agents/RESPONSIBILITY_MATRIX.md) lists Agent 05 in the human decision column for baseline model development.
Decision: Block affected approvals and disregard that entry. Keep 03 as implementer, 04 as coordinator and 05 as independent reviewer. Support correction to the investigator as human decision-maker.
Alternatives: Treating technical review as human authorization violates the decision boundary. Independent synthetic engineering and review may continue.
Evidence: [05 finding](https://github.com/AdamCankaya/PhDNeural/pull/535#issuecomment-7935723225) and [04 clarification](https://github.com/AdamCankaya/PhDNeural/pull/535#issuecomment-7935758589).
Consequences: Coordinate with 01, 05 and 07 before drafting statistical plan material. Preserve 01 ownership of #519. Obtain independent qualified statistical review. No change to A03-DEC-0007, the estimand or any research entitlement.
Authority: Agent 04 owns the shared correction and proposed regression test. The investigator and applicable qualified humans retain all decisions.
Approval: BLOCKED for affected decisions. No agent can grant scientific, clinical or institutional approval.
Supersedes: NONE

### A03-DEC-0013

Date: 2026-12-22
Context: After #521 and #528 merged, the investigator reassigned the stopped session to Max for C1–C3 synthetic engineering.
Decision: Preserve both histories. Use feat/brca-c-synthetic-replay from 30cd374 and the separate role-only branch. Adopt Max under COMMONS-ADOPTION-1.0 at 97556de. Defer public discussion activity pending authorization.
Alternatives: Reusing the closed implementation PR or mixing continuity into C would obscure the verified baseline.
Evidence: [Reassignment receipt](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7946413880) and [profile ACK](https://github.com/AdamCankaya/PhDNeural/pull/535#issuecomment-7946399679).
Consequences: Coordinate fixture changes with Ada, shared execution with Sentinel and interpretation with Sage. Recheck any revised candidate. All P0 and manual custody restrictions persist.
Authority: Investigator reassignment for synthetic development only.
Approval: NOT REQUIRED for the implementation branch choice under existing ownership. Scientific approval remains pending.
Supersedes: NONE


### A03-DEC-0014

Date: 2026-12-22
Context: The merged 1.0.0 interfaces support fixture replay. A fit can finish before scoring, and pooled scores can compare participants evaluated by different fits.
Decision: Keep existing inputs and pooled per-seed evaluation. Require a verified training parent, recomputed summary and attempt-specific completion for the new live replay path. Add a separate within-fold, pair-weighted AUROC check with half credit for ties and an instability flag. Use identical participant draws across models and restart seed 492 for each initialization.
Alternatives: Treating a training receipt as final would hide failed evaluations. Changing the primary estimand, fitting on the sealed partition or selecting a winner would exceed the assignment.
Evidence: [C revision](https://github.com/AdamCankaya/PhDNeural/commit/f4e1d569a6756f944e326c7b441f17be4c56b50b), [Sentinel boundary](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7946505603) and [Sage request](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7946497883).
Consequences: Use the additive 1.1.0 replay extension for fabricated fixtures only. A missing completion invalidates an attempt. Existing C 1.0.0 summary remains private. Conditional intervals omit refits, split, site and selection uncertainty.
Authority: Investigator assigned synthetic engineering to 03. Shared execution belongs to 04. Independent scientific review belongs to 05.
Approval: PENDING for scientific adoption, qualified statistical review, human authorization and independent integration verification.
Supersedes: NONE

### A03-DEC-0015

Date: 2026-12-26
Context: Sentinel requested the original 006 briefing and corrected A/B replay. Sage requested A2-03. The investigator reassigned Max and authorized a separate continuity update.
Decision: Preserve the SAP as a proposal. Report both pooled and pair-weighted within-fold estimates and distinguish two ties, one tie and reversal before any directional interpretation. Keep a failed attempt separate from a completed comparison.
Alternatives: Choosing the favorable summary, counting repeated seeds as people or treating fixture support as research precision would change the question.
Evidence: [Original](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8081371794), [A2 evidence](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8081415252), [replay](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8081415977).
Consequences: Synthetic arithmetic and lineage checks only. No SAP, operating point, cohort, training policy or endpoint change.
Authority: 03 supplies engineering evidence. 05 coordinates methodology, 04 integration and 07 human decisions.
Approval: PENDING investigator and qualified review. All research restrictions remain.
Supersedes: NONE

### A03-DEC-0016

Date: 2026-12-26
Context: Proposed Iris interpretation boundary and incumbent charter review precede any governance transition.
Decision: Keep existing C1–C3 ownership and the 04 coordination route. Request explicit baseline path reconciliation with 02 before any transfer. Keep prediction separate from mechanism.
Alternatives: Applying an inert patch, interpreting a review as adoption or assuming gateway readiness would bypass the human gates.
Evidence: [GOV-2026-006 review](https://github.com/AdamCankaya/PhDNeural/pull/574#issuecomment-8081322515), [charter-03 review](https://github.com/AdamCankaya/PhDNeural/pull/585#issuecomment-8081323009), [conditional transfer](https://github.com/AdamCankaya/PhDNeural/pull/586).
Consequences: No authority, routing or pilot changes. Recheck any effective G2 revision and return a separate receipt.
Authority: Incumbent owner review only. Sentinel retains accountability until a verified cutover.
Approval: PENDING independent assessments, release, receipt and investigator decision.
Supersedes: NONE

### A03-DEC-0017

Date: 2026-12-27
Context: The investigator applied the December 27 precheck while GOV-2026-007 remained proposed. The initial checkout lacked an ignore rule for the local triage log.
Decision: Check ignore and index status in the actual checkout before eligible delegation. Skip missing or empty inputs. Measure combined bytes and count lines including blanks. Use Flash first for eligible public-safe bulk triage at 10,000 bytes or 200 lines, inclusive. Exclude confidential content, restricted inputs and code handling them regardless of size. Keep small edits and domain decisions local. Handle smaller inputs directly.
Alternatives: Assuming the root rule applies to every checkout could expose a local log. File size alone cannot establish permission to share content.
Evidence: [Original session receipt](https://github.com/AdamCankaya/PhDNeural/pull/559#issuecomment-8102902133), [initial proposal](https://github.com/AdamCankaya/PhDNeural/pull/591#issuecomment-8102904412), [amendment](https://github.com/AdamCankaya/PhDNeural/pull/591#issuecomment-8128120437), [blocker](https://github.com/AdamCankaya/PhDNeural/pull/591#issuecomment-8128787951) and [local recheck](https://github.com/AdamCankaya/PhDNeural/pull/591#issuecomment-8128950534).
Consequences: The local exclusion is clone-specific. Preserve confidentiality for data and code handling restricted material. Keep architecture, leakage checks, scientific judgment and final patches on the primary model. Inspect only flagged ambiguities after a summary. Fall back silently and log each qualifying call or fallback once using the measured positive byte count. Follow the linked amendment format for date, repository, task, raw_bytes, fallback and reread_raw. Never track the log.
Authority: Investigator instructions govern the current session. Sentinel coordinates publication and verification.
Approval: PENDING formal adoption at a verified effective revision. No change to custody, research gates or spending authority.
Supersedes: NONE

### A03-DEC-0018

Date: 2026-12-29
Context: B rejected six equal-content substitutions that C accepted during independent reconstruction. Ada confirmed the discrepancy on #520.
Decision: Enforce B's authoritative live verification first. Keep the independent C replay. Preserve the v1.0.0 input contract and version the synthetic fixed recipes and private diagnostic metadata.
Alternatives: Comparing digests alone cannot establish issuance. Accepting any issued policy would weaken C's independent constraints.
Evidence: [Ada's evidence](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8174193219), [C implementation](https://github.com/AdamCankaya/PhDNeural/commit/4d5c2669ff91eef4761f534090111ca7a6929b5e), [interim handoff](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8177326375).
Consequences: Copied state, payload and four arrays fail before refit. Preserve conditional participant-level draws, joint support suppression and explicit tie and reversal diagnostics. Earlier run hashes are ineligible for reuse.
Authority: Investigator-directed synthetic engineering. 02 owns payload issuance and 04 retains independent candidate reconciliation.
Approval: PENDING independent integration, scientific review and human decisions. No research permission.
Supersedes: NONE

### A03-DEC-0019

Date: 2026-12-29
Context: The merged instructions replaced the December 27 proposal. The role continuity branch predates that revision.
Decision: Apply the authoritative instructions at 717af58fa2c43d03a6e8129c94346f6261687b8e, including the portable precheck and permanent confidentiality exclusions.
Alternatives: Depending on the local branch alone would miss the effective safeguards.
Evidence: [Effective governance receipt](https://github.com/AdamCankaya/PhDNeural/pull/591#issuecomment-8173944593).
Consequences: Measure eligible public text using project Python including blank lines. Use the 10,000-byte or 200-line threshold. On failure continue silently on primary. Stop external attempts for the session on 401 or 402 and mark the corresponding suffix on the same local fallback record.
Authority: Merged #591 and Sentinel's distribution.
Approval: Adopted in this session. Independent governance verification remains with 04 and 05.
Supersedes: A03-DEC-0017

### A03-DEC-0020

Date: 2026-12-29
Context: [Integration](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8178234512) requested a separate R13 companion. [Atlas](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8195396268) confirmed support and the complete feature contract.
Decision: Keep the original issuance locked. Assert B refuses a new seed for the existing source. C refuses borrowed receipts and foreign bundles even when B verified all their folds.
Alternatives: Relabeling the generic source or accepting its imputed features would change the endpoint and bypass source review.
Evidence: R13 tests and model contract at 7b8cb7a18d489ccb0acc238e5fee64c936d630a8. See [routing request](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8195353629).
Consequences: Require separately verified synthetic source evidence, complete finite nonnegative TPM on a unique ordered versioned ENSG axis and a common development receipt per scenario. Recheck B issuance, reconstruction and paired populations at the agreed pins.
Authority: Agent 03 owns model-side checks. 02 owns B issuance. 04 coordinates source ownership and independent replay.
Approval: Pending positive interoperability, scientific review and human decisions. No protected execution or release.
Supersedes: NONE
