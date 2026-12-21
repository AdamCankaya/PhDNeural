# Agent C progress

- Branch `feat/brca-c-models-evaluation` from `04c5675`. Coordination [#520](https://github.com/AdamCankaya/PhDNeural/issues/520).
- Reviewed the preview, A's provisional endpoint card and B's registration. No frozen endpoint, split, mapping or approved research run.
- C owns `src/models/brca_baselines.py`, paired development predictions, `src/evaluation/brca.py`, C tests and research notes under BASIL.
- Shared runner, configuration and environment lock remain with integration.
- C1 implements the B 0.1.0 adapter and fixed baselines in `src/models/brca_baselines.py`. See `docs/research/BRCA_MODEL_CONTRACT.md`.
- C1 pushed at `310d16e`. C2 and C3 add `src/evaluation/brca_oof.py`, `src/evaluation/brca.py` and `tests/test_brca_evaluation.py`.
- A2 `2ba8906` replaces the ordered-stage proposal with provisional binary nodal status. Verified A's schema and synthetic example. B fold contract 0.1.0 reviewed.
- Initial suite passed 55 tests plus 32 subtests. Both audits completed. Bound policy to the full approved-for-testing specification and added aligned labels to fold digests.
- Post-audit suite passed 57 tests plus 32 subtests. Direct synthetic replay passed against A `2ba8906` and B `79a9864`. Added `tests/test_brca_model_integration.py` to replay after integration.
- Next milestone is the C2/C3 handoff, PR and CI. Integration must await research approval before changing the synthetic guard.
