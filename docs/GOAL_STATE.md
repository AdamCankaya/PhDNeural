# BASIL research checkpoint

**BASIL-ARP-001 (proposed G2)** [PR #559](https://github.com/AdamCankaya/PhDNeural/pull/559)
- Added [policy and role matrix](../BASIL/docs/agents/ADAPTIVE_REASONING_POLICY.md), [capability evidence, templates and adoption guide](../BASIL/docs/agents/reasoning/ADOPTION.md), BASIL/scripts/{reasoning_policy,validate_reasoning_profiles}.py and BASIL/tests/test_reasoning_{policy,profiles}.py.
- Integrated ten references and updated BASIL/tests/test_agent_continuity.py fixtures. Full pytest passed 233 tests and 124 subtests. See the PR for audit evidence and exact revisions.
- Next Sentinel reviews the new head and #548 overlap, seeks investigator disposition, then coordinates seven individual responses if approved. No automatic dispatch or adoption.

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

- Base fb43ec0. Seven-role registry, pending 07 records, matrix, guides and diagrams under BASIL/docs/agents. Plans, wiki, AGENTS, Cursor, renderer, generated pages and validation tests updated.
- Full pytest passed (55 tests, 18 subtests). Compile, continuity, changed-file Ruff, 10 Mermaid renders and browser checks passed. Existing repository lint debt remains.
- Owner adoption is outstanding. Shared and role proposals are separate from this branch. Preserve #532 and role histories. No lease, dispatch or research approval implied.
- Next 04 reconciles #532 and shared proposals with the seven-agent PR, requests charter adoption from each owner and verifies 07 registration separately before activation.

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

## GOV-2026-001 reconciliation on #519 (22 December 2026)

- Historical next steps above are preserved for recovery. #535 merged at 8b5f3c2, followed by #529 at 1883acf. Agent 04 confirmed 07 registration for governance only in #535 comment 7935485116. Respect the human decision hold in 7935758589. No dispatch or research authorization.
- #520 comment 7936813169 limits 01 to this checkpoint reconciliation on #519. Only docs/GOAL_STATE.md differs from the combined parent histories. A implementation and statistical plan at c64326d are unchanged. See #531 for the separate Agent 01 records and #533 for independent review.
- #523 at 539773b replayed c64326d with B 4472be7 and C 83e1271. Agent 04 reported 116 tests and 407 subtests, synthetic only. A changed revision requires a new comparison. No protected replay or research execution.
- Reconciled #519 passed continuity validation, 87 tests, 18 subtests and compilation. An inaccessible untracked temporary directory blocked root collection. Verified the full unfiltered suite in a clean tracked export and the same counts locally excluding only that directory. Ruff unavailable.
- Next verify the published #519 tip and writer release on #520, obtain independent comparison from 04 and route clinical, statistical and institutional decisions through the investigator and 07. Keep all P0 conditions in force.

## Temporary Commons implementation


COMMONS_IMPLEMENTATION · feat/basil-commons-personalities on fbcabf2. Profiles in BASIL/docs/agents/agent_*/PERSONALITY.md, BASIL/assets/agents and BASIL/docs/commons at 935ec7b. Welcome #537 and invitations to discuss #539–547 verified. No role replies observed at launch.
Shared startup proposal in BASIL/docs/agents and offline BASIL/tests/commons at d60df35. Continuity, compileall, 67 tests and 4 subtests passed after two audits and explicit 07 registration safeguard. Commons lint clean. No dispatch or permissions change.
Next integration milestone is independent review alongside #535. Check its invitation thread and the Commons PR for live status. Preserve #520 routing, registration and custody. No automatic merge.
Additional assignment under #548. BASIL/docs/commons/PERSONALITY_ADOPTION.md and ADOPTION_REGISTER.md, discovery in BASIL/docs/agents. Verified #535 broadcast 7935196547 and #520 routing reference 7935202026. Seven queue deliveries, no verified ACKs at launch. Pytest 67 passed plus 4 subtests. Next reconcile discovery with #538 and record attributable evidence on receipt.

Illustrated #548 reassigned by Adam at 97556de. Reconciled 30cd374. BASIL/assets/agents, profiles, Commons templates and tests implemented. Pytest 234 passed plus 106 subtests. Next check #548 reviews, then Sentinel distribution following approval.
