# BASIL research checkpoint

- BASIL stands for Biologically Adaptive Search and Informed Learning. The project now lives in BASIL/.
- Incorporated the merged #516 research preview and Paper 1 milestones into BASIL/phd_basil_master_plan.md and BASIL/docs/plans/ROADMAP.md.
- Updated BASIL/src, scripts, tests, Docker configuration, publications, wiki sources, site pages, GitHub workflows and setup instructions. Legacy website links redirect and saved progress remains readable.
- The published mapping in BASIL/.basil_open_issues.json retains #491-514. Preserve private sync state and historical issue discussions.
- Local verification passed 42 pytest tests and compileall. Browser checks confirmed the 24 issue links on both pages and legacy progress loading.
- Next research milestone is S1. Audit BRCA baseline features and endpoint eligibility, establish patient-grouped splits and fit preprocessing inside training folds. Compare elastic net with a fixed MLP for the 30 April 2027 supervisor preview.

## Continuity governance bootstrap

- Branch docs/agent-continuity-protocol. Added BASIL/docs/agents/, AGENTS.md guidance, BASIL/.cursor/rules/agent-continuity.mdc, BASIL/scripts/validate_agent_continuity.py and BASIL/tests/test_agent_continuity.py.
- Offline validation and compileall passed. Pytest passed 51 tests and 4 subtests after two audits and stronger handoff checks. Next review the governance PR and reconcile concurrent role records with owners before adoption.

## Agent 01 research history on #519

- Agent A · 21 Dec 2026 · `feat/brca-a1-a2-endpoint-audit`, PR #519. Preserve 33a0fdf and 21e79d2. Coordination on #520.
- 2ba8906 publishes provisional v1.0.0 for archived tumor characterization, AJCC 7 pN0 vs pN1–3, subject to pathology review. Supersedes v0.1 overall stage. Synthetic engineering only.
- 8ddfa14 added release-pinned acquisition. b2cdd18 added P0 source and label lineage. GDC release 46.0 verified twice, 1,111 primary files checked and 401 matches (192/209) under the provisional definition. Full private audit replay passed. Preserve all ignored research material. No real split or fitting.
- Paths under BASIL include src/data/adapters/brca/, scripts/audit_brca_preview.py, experiments/brca/, docs/data/brca_*.md and tests/test_brca_{endpoint,inventory,research_audit}.py.
- Verification passed 73 pytest tests, 73 unittest tests and compileall. Ruff unavailable. Independent A reviewers cleared all high/medium findings after fixes. This does not certify the downstream P0 gate.
- Agent A review increment 496d097 adds BASIL/scripts/verify_brca_source.py, src/data/adapters/brca/fixture_parent.py, tests/test_brca_research_audit.py and experiments/brca/SOURCE_BINDING.md. Original pinned endpoint, audit programs and private evidence unchanged. Offline replay reverified 401 distinct links. 74 pytest tests and compileall passed. Ruff unavailable. Independent boundary reviews found no High or Medium issues.
- A1 acceptance and institutional checklist in BASIL/docs/data/brca_A1_acceptance.md and brca_institutional_review.md. See BASIL/experiments/brca/A2_SCIENTIFIC_REVIEW.md, STATISTICAL_ANALYSIS_PLAN.md, endpoint.md and handoff.md for decisions. C and Integration acknowledged additive helpers on #520.
- Next milestone is clinical, statistical and institutional review plus B retrospective projection, C shared lineage and Integration verification of protected source replay, isolation and authorization before any research partition. No endpoint or split freeze yet.

## Current checkpoint after governance adoption

- #524 and #527 merged on main at c29347e and fb43ec0. The earlier next steps above are historical. A and 04 agreed to reconcile this checkpoint on #519 only in #520 comment 7928601524.
- A1 evidence at e1a445f is ready for independent protected review. A2 remains provisional. See BASIL/experiments/brca/A2_SCIENTIFIC_REVIEW.md and STATISTICAL_ANALYSIS_PLAN.md for pending questions from 05 and 06. No endpoint, model, data, split or metric contract changed.
- Agent 04 reports 116 tests and 407 subtests on the earlier combined synthetic candidate in #523 at 4f45419. Only P0 items 5 and 10 have engineering acceptance. Recheck the updated candidate separately.
- On #519 with fb43ec0, the continuity validator, 83 pytest tests, four subtests and compileall passed. Ruff unavailable. Independent review requested an explicit limit on interpreting within-fold rankings from different fits. The SAP now records that limit.
- Next obtain pathology, supervisor, statistical and institutional decisions. Coordinate independent source replay, isolation and authorization with 04 before any real partition or training. Monitor #520 and the latest Agent 01 continuity PR.
