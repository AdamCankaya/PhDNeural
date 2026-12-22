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

## Seven-role standardization (temporary documentation integration)

- Isolated from implementation. Registry and pending 07 bootstrap in BASIL/docs/agents. Shared edits awaiting #532 coordination.
- Plans, matrices and generated pages prepared. Pytest pending. Next validate the registry and browser output, audit and route adoption through 04.
