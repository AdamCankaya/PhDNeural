# Agent C progress

- [PR #521](https://github.com/AdamCankaya/PhDNeural/pull/521) on `feat/brca-c-models-evaluation` from `04c5675`. [Coordination and handoff](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7904307112). References #492.
- C1 `310d16e` implements fixed CPU baselines and the B fold adapter in `src/models/brca_baselines.py`. Synthetic tests in `tests/test_brca_baselines.py`.
- C2 and C3 `cff302e` implement paired development inference in `src/evaluation/brca_oof.py` and binary evaluation in `src/evaluation/brca.py`. See `tests/test_brca_evaluation.py`, `tests/test_brca_model_integration.py` and [model contract 0.2.0](BRCA_MODEL_CONTRACT.md).
- A2 `2ba8906` supersedes ordered stage with provisional binary nodal status. A confirmed the schema unchanged at `8ddfa14`. B confirmed fold contract 0.1.0 compatibility. Both acknowledged C 0.2.0 on #520.
- Two independent audits completed. The parser checks the complete specification digest. Fold hashes cover aligned labels, IDs, ordered features and matrices. Regression tests also cover malformed rosters and receipt errors.
- Post-audit pytest passed 57 tests and 32 subtests. One integration test skipped in the C-only tree. Ran it separately with published A `2ba8906` and B `79a9864`. The synthetic reports matched exactly across repeated execution. Compilation passed. Ruff unavailable.
- [Push](https://github.com/AdamCankaya/PhDNeural/actions/runs/50747054267) and [PR](https://github.com/AdamCankaya/PhDNeural/actions/runs/50747197001) unit checks passed for `cff302e`.
- **Next milestone for integration** is to combine A, B and C in a review tree, run the cross-track test and supply the shared runner, configuration, lock and process-level resource checks. Obtain reviewed endpoint, split and preprocessing approval before any research use. Keep the synthetic guard in place.
