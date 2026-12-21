# BASIL research checkpoint

- BASIL stands for Biologically Adaptive Search and Informed Learning. The project now lives in BASIL/.
- Incorporated the merged #516 research preview and Paper 1 milestones into BASIL/phd_basil_master_plan.md and BASIL/docs/plans/ROADMAP.md.
- Updated BASIL/src, scripts, tests, Docker configuration, publications, wiki sources, site pages, GitHub workflows and setup instructions. Legacy website links redirect and saved progress remains readable.
- The published mapping in BASIL/.basil_open_issues.json retains #491-514. Preserve private sync state and historical issue discussions.
- Local verification passed 42 pytest tests and compileall. Browser checks confirmed the 24 issue links on both pages and legacy progress loading.
- Agent A · 21 Dec 2026 · `feat/brca-a1-a2-endpoint-audit`, PR #519. Preserve 33a0fdf and 21e79d2. Coordination on #520.
- 2ba8906 publishes provisional v1.0.0 for archived tumor characterization, AJCC 7 pN0 vs pN1–3, subject to pathology review. Supersedes v0.1 overall stage. Synthetic engineering only.
- 8ddfa14 added release-pinned acquisition. b2cdd18 added P0 source and label lineage. GDC release 46.0 verified twice, 1,111 primary files checked and 401 matches (192/209) under the provisional definition. Full private audit replay passed. Preserve all ignored research material. No real split or fitting.
- Paths under BASIL include src/data/adapters/brca/, scripts/audit_brca_preview.py, experiments/brca/, docs/data/brca_*.md and tests/test_brca_{endpoint,inventory,research_audit}.py.
- Verification passed 73 pytest tests, 73 unittest tests and compileall. Ruff unavailable. Independent A reviewers cleared all high/medium findings after fixes. This does not certify the downstream P0 gate.
- Next milestone is clinical and institutional review, peer acceptance of the P0 companion on #520, and joint source, isolation and split verification with B, C and Integration before freezing any participant assignments. See experiments/brca/handoff.md.
