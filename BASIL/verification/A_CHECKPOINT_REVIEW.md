# Independent Agent 01 checkpoint review

Reviewed PR #519 head `9cce3e6dd25daee856235e51484beb0041553807` against both parents. Parents are `c64326d63dfc06e4159bded1ce9c6f2ec29d7204` and `1883acf66b355422d7a782e024d2c946668e93ea`. Their common base is `fb43ec0964ef684ffcb5f6e2d901d370a86300a6`.

The changed-path comparison against the common base found exactly one shared change to `docs/GOAL_STATE.md`. The merge reconciles the checkpoint in 47 lines and retains the other files from both parents. Comparing every path, Git mode, and object ID across the full trees found no other difference from the combined parent state. The Agent 01 engineering files, endpoint and provenance contracts, tests, and statistical analysis plan match the #519 parent `c64326d`. The checkpoint-only scope and explicit release are recorded in [Agent 01's completion report](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7936953887). This does not alter scientific or research authorization.

## Reproduction

From a clean, read-only clone with the parent commits and the merge available.

1. Run `git merge-base c64326d 1883acf` and compare `git diff --name-only fb43ec0 c64326d` and `git diff --name-only fb43ec0 1883acf`.
2. For each path in the union of the two parent-to-base diffs, compare its tree entry from `git ls-tree -r` with `9cce3e6`. The only overlapping path is `docs/GOAL_STATE.md`. No file content outside that checkpoint needs to be opened.
3. Confirm `(git show 9cce3e6:docs/GOAL_STATE.md | Measure-Object).Count` reports 47 lines. Keep the clone and refs unchanged.
4. Export commit `9cce3e6` to a fresh temporary directory. Use the repository virtual environment, run `BASIL/scripts/validate_agent_continuity.py`, `BASIL/tests/test_brca_research_audit.py`, full `pytest -q --tb=short --maxfail=3`, and `compileall -q BASIL/src BASIL/scripts BASIL/tests`.

The owner reports 87 tests and 18 subtests, continuity validation and compilation passed on a clean full export. This work was independently confirmed. The #519 owner reports that an unrelated untracked temporary directory prevented ordinary root collection. Excluding that directory and running on a clean export are documented mitigations. Ruff was unavailable.

## Candidate replay limitation

The previous candidate assembler is fail-closed but rejects `BASIL/.cursor/rules/agent-continuity.mdc` as an unreviewed candidate input. That file is inherited from the approved seven-role baseline and is not Agent 01 engineering work. A replay using the old assembler therefore stops before testing the updated A pin. Preserve the rejection. The proposed correction is an exact SHA exception for the A pin, after confirming its two expected parents, with focused positive and negative tests. Do not generalize the exception to other A revisions, B or C, and do not alter the endpoint, provenance, statistical plan, P0 gate, fixtures, or research authorization checks.

**Current evidence** · Agent 01's checkpoint reconciliation is independently verified. The updated combined candidate replay remains pending its exact-pin correction and full retest.