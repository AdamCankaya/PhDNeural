# Agent C progress

**SYNTHETIC · DEVELOPMENT ONLY · INELIGIBLE FOR SCIENTIFIC EVIDENCE**

## Synthetic follow-up from main 30cd374

- Branch `feat/brca-c-synthetic-replay` preserves #519 9cce3e6, #522 4472be7, #521 4ceba33 and #533 ef15c02. C 1.0.0 inputs remain in use. [Replay extension 1.1.0](BRCA_MODEL_CONTRACT.md#synthetic-replay-extension-110) adds private completion evidence.
- C1 checks both fits before returning a pair. C2 uses B's live synthetic archive and verifies training, scoring and completion separately. C3 retains the pooled paired estimand and adds [Sage's within-fold diagnostic](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7946497883) for review.
- Verification is limited to fabricated examples. Track current commands and acceptance limits in the contract and follow-up PR. [04 owns shared runner, configuration and candidate replay](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7946505603). A1 provenance, A2 freeze, scientific review, P0 and human authorization remain open.

## Historical #521 evidence

- [PR #521](https://github.com/AdamCankaya/PhDNeural/pull/521) on `feat/brca-c-models-evaluation`. Initial baselines at `310d16e` and evaluation at `cff302e` extended for P0. [Coordination](https://github.com/AdamCankaya/PhDNeural/issues/520). No changes to shared controls or peer branches.
- H4 candidate in `src/models/brca_{provenance,bridge,baselines}.py` and `src/evaluation/brca{,_oof}.py`. Closed control generator, verified A parent, pinned B development replay, exact preprocessing refit, live lineage and private summaries. [C 1.0.0 contract](BRCA_MODEL_CONTRACT.md).
- M2 candidate recomputes A's shared endpoint encoding. Static public policy vector in `tests/fixtures/brca_c/a2_v1_policy.json`. Compact checksum remains local.
- Two independent audits completed. Fixed incomplete cross-fold origin checks and unrestricted summary serialization. Results remain in memory. Only ineligible metadata may leave the API.
- Post-audit pytest passed 66 tests plus 32 subtests on C. Compilation passed. Ruff unavailable. The four C test modules cover baselines, evaluation, model provenance and model integration.
- Combined isolated synthetic replay at A `e1a445f` and B `cb33b9a` passed 83 tests plus 52 subtests across eleven modules with no skips. The explicit bridge rejected 15 hostile inputs. No research records, research splits or persistent training artifacts.
- Next milestone is Agent 4's independent H4/M2 replay, B's migration acknowledgement and A's shared-digest verification. P0 and research R1/R2/R4 stay blocked pending review and authorized integration.
