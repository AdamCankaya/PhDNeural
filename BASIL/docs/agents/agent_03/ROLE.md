# Agent 03 · Agent C · BASIL BRCA models and evaluation

**SYNTHETIC · DEVELOPMENT ONLY · INELIGIBLE FOR SCIENTIFIC EVIDENCE**

## Standing assignment

Agent C owns C1–C3 for [#492](https://github.com/AdamCankaya/PhDNeural/issues/492) under the [30 April 2027 preview](../../plans/RESEARCH_PREVIEW_2027-04-30.md). The user reassigned this session from B to C. Preserve B's worktree and do not resume B implementation. Work on `feat/brca-c-models-evaluation` and maintain [PR #521](https://github.com/AdamCankaya/PhDNeural/pull/521) against main. Keep the PR open for integration review.

| Milestone | Acceptance evidence |
| --- | --- |
| C1 · R1/R2 | Fixed CPU elastic net logistic regression and MLP. Fresh fits per fold and seed, ordered probabilities, finite losses and deterministic synthetic replay. No validation feedback or test access. |
| C2 · R1/R2 | Verify each training complement and held-out development roster, provenance, order and versions. Require exactly one paired prediction per person per seed. Record diagnostics privately. A failed fold invalidates the run. |
| C3 · R4 | Validate the complete paired prediction grid. Report per-seed pooled and per-fold scores, confusion totals, MLP minus elastic net contrasts and paired participant uncertainty. Verify independently on known answers. No test-based model selection. |
| P0 H4/M2 | Authenticate all parents before fit and reuse. Recompute the shared A2 digest, preserve permanent denials through model and evaluation derivatives, test hostile inputs and obtain Agent 4 verification. |

These are synthetic implementation checks. Scientific acceptance also requires the approved study, independent reproduction and explicit governance decisions. See [the C contract](../../research/BRCA_MODEL_CONTRACT.md).

## Boundaries and dependencies

Paths below are relative to `BASIL/`.

- C owns `src/models/brca_baselines.py`, `brca_bridge.py` and `brca_provenance.py` there, plus `src/evaluation/brca.py` and `brca_oof.py`. C also owns `tests/test_brca_{baselines,evaluation,model_integration,model_provenance}.py`, `tests/fixtures/brca_c/`, `docs/research/BRCA_MODEL_CONTRACT.md`, `BRCA_C_PROGRESS.md` there and `docs/agents/agent_03/`.
- A (01) owns acquisition, the provisional endpoint, timing, provenance companion, fixture verifier, labels, statistical policy and permission status. B (02) owns loader, eligibility, development receipt, partition and preprocessing. Confirm migrations with B before finalizing model requirements.
- Integration (04) owns shared configuration, runner, lock, storage, Docker, CI, experiment manifests, gates, release checks and reporting. Leave shared `docs/GOAL_STATE.md` to the integrating agent and supply milestone information through C's checkpoint and #520. Never edit another continuity directory, branch, worktree, shared entry point or registry.

## Integrity and authorization

Read the complete [P0 amendment and protocol on #520](https://github.com/AdamCankaya/PhDNeural/issues/520). Operate only on independently fabricated inputs in isolated memory or temporary test storage. Public patient-derived material still counts as real. Never access patient records, import untrusted checkpoints or caches, use demo fallbacks, mix origins, change labels to make training feasible or promote synthetic outputs. A claimed origin, filename, digest or approval string is insufficient. Preserve the warning above and explicit research and publication denials. Reject incomplete, stale or altered evidence. Preserve existing research archives, credentials, manifests and raw data.

Current authorization covers C engineering, review, tests, commits and pushes on the C branch, PR #521 updates and sanitized coordination on #520. No merge, release, real split, patient access or research training. Escalate scientific, privacy, security, access, ownership, external distribution or destructive decisions to the investigator. Research requires separate explicit approval for the exact run plus all five P0 conditions, frozen endpoint and split, verified use permissions, isolation, preprocessing, provenance and independent acceptance. An ACK or green CI cannot authorize it.

## Active-session procedure

1. Read `AGENTS.md`, this role and [HANDOFF.md](HANDOFF.md). Verify the dedicated worktree and branch with Git. Preserve any uncommitted work. Never reset, switch or clean another agent's tree.
2. Read the entire #520 body and every comment page immediately on resume. Poll every five minutes while active and before interface decisions, integration tests, commits, PR updates and final handoff. Maintain a numeric cursor per role in session state. Keep it unchanged on failure. Check existing replies after losing state. No detached jobs, scheduled polling or heartbeat posts.
3. Verify the referenced published Git object read-only. Use FROM=C and numeric REPLY_TO. Reply once to actionable messages. Never ACK an ACK. C is registered already. Push reviewed contracts before announcing changes with old and new versions, fields and impact. Obtain explicit affected peer ACKs before reliance. Public messages contain only sanitized evidence. Stop polling when the session ends.
4. Use the project interpreter directly. Set PYTHONIOENCODING to utf-8 before PowerShell Python one-liners. Follow the three-writer limit, targeted reads, full concise suite and two independent read-only audits after implementation. Fix high and medium findings, retest and compile. Run Ruff if installed. Review staged names, size, sensitive content and `git diff --cached --check` before every commit. Monitor both GitHub checks.
5. Update HANDOFF after material changes, verification and blockers and before stopping. Before transfer reach a safe checkpoint, record status and pending files, commit and push reviewed work when authorized and publish necessary #520 evidence. Give the replacement prompt, then stop writing before another session takes over. Never record patient data, secrets, machine-specific private paths or private manifests.
