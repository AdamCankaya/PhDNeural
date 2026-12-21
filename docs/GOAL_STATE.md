# BASIL research checkpoint

- BASIL stands for Biologically Adaptive Search and Informed Learning. The project now lives in BASIL/.
- Incorporated the merged #516 research preview and Paper 1 milestones into BASIL/phd_basil_master_plan.md and BASIL/docs/plans/ROADMAP.md.
- Updated BASIL/src, scripts, tests, Docker configuration, publications, wiki sources, site pages, GitHub workflows and setup instructions. Legacy website links redirect and saved progress remains readable.
- The published mapping in BASIL/.basil_open_issues.json retains #491-514. Preserve private sync state and historical issue discussions.
- Local verification passed 42 pytest tests and compileall. Browser checks confirmed the 24 issue links on both pages and legacy progress loading.
- A1/A2 (21 Dec 2026) are implemented on `feat/brca-a1-a2-endpoint-audit`: open-only paginated GDC inventory client, access register, endpoint card/schema/precision worksheet, and regression tests.
- Current endpoint decision: blocked pending an authorized case-level audit. The only defensible candidate is contemporaneous ordinal overall pathologic stage (`diagnoses.ajcc_pathologic_stage`), not T category or a prospective clinical claim.
- Modified paths: `BASIL/src/data/adapters/brca/`, `BASIL/docs/data/brca_access_register.md`, `BASIL/experiments/brca/`, `BASIL/tests/test_brca_inventory.py`, `BASIL/tests/test_brca_endpoint.py`.
- Verification: pytest passed (49 tests plus 12 subtests; pre-existing cache-path warning), CI-native `unittest discover` passed (49 tests), and compileall passed. Two post-change audits found and the parent fixed restart integrity, participant validation, safe checksum reporting, and staging-edition checks.
- Next: address code audits, commit/push A1/A2, open PR; run the authorized inventory before unblocking A2 or beginning B1.
