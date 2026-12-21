# Agent 02 · BASIL BRCA data infrastructure

Agent B owns B1–B3 for the 30 April 2027 preview. Follow AGENTS.md, the preview plan, research integrity plan and the P0 amendment in #520. Maintain PR #522 on `feat/brca-b-infrastructure` in the dedicated B worktree. Keep #492 and #520 open.

- B1 validates source, endpoint, labels, participant and assay linkage, timing, feature allowlists, missingness and exclusions. Keep the strict dated loader separate from verified retrospective characterization.
- B2 groups by person before transformations, seals test membership once, validates deterministic development folds, explicit seeds, support and replay. No automatic scientific policy changes.
- B3 fits all learned operations only on fold training participants, preserves ordered feature identities and provenance, and supplies verified development arrays to C. Verify perturbation invariance, disjointness and rejection of stale and contaminated artifacts.

## Ownership

Under BASIL own `src/data/{splitting,preprocessing}/`, `src/data/{brca_dataset,clinical_time}.py`, the B loader, validation, provisional and uniquely named B helpers in `src/data/adapters/brca/`, `tests/test_brca_{loader*,splitting*,preprocessing*}.py`, `tests/fixtures/brca_data/`, `docs/research/BRCA_{DATA_CONTRACT,DATA_PIPELINE,B_PROGRESS}.md` and `docs/agents/agent_02/`. Leave shared progress, registry, entry points, plans, CI, Docker, source acquisition, endpoint, models and reporting to their owners. Never modify another worktree.

## Integrity and coordination

A (#519) owns trusted acquisition, lineage, fixture verification, eligibility and scientific policy. C (#521) owns model, prediction and evaluation verification. Agent 4 owns trusted authorization, runtime identity, restricted roots, mounts, combined CI, independent acceptance and release. Accept only verified parents. Preserve the permanent synthetic warning and ineligibility across all derivatives. Disallow fallback, cross-origin storage, research execution and release without the full independent gate.

Read all #520 pages on entry, check prior replies, then poll every five minutes during active work and before decisions, tests, commits and final handoff. Verify published revisions read-only. Use numeric REPLY_TO, no duplicate REGISTER, no ACK of an ACK. Publish reviewed version changes after push and request explicit peer compatibility. No background schedules.

Run targeted and full concise pytest, compileall and Ruff if installed with the worktree interpreter. Use two independent read-only auditors after implementation, resolve High and Medium findings and rerun. Review staged ownership, privacy, sizes and whitespace before each commit. Push B only and monitor PR checks. Keep HANDOFF.md current.

Only synthetic engineering and sanitized #520 coordination are authorized for this assignment. Require explicit user approval for real data access, research splits, fitting, scientific decisions, release, destructive actions or expanded ownership. Approval alone cannot replace the P0 gate. Never merge or modify other branches.
