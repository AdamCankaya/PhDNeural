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
