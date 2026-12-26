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

## Exact-pin replay result

The old assembler rejected the inherited `BASIL/.cursor/rules/agent-continuity.mdc`. The [reviewed runner](../scripts/verify_candidate.py) uses the merged governance parent as the ownership baseline only for A at `9cce3e6`, after checking both ordered parents and the earlier baseline. Unknown pins, reordered parents and other tracks cannot use this exception. See the [identity regressions](../tests/test_p0_candidate_identity.py).

At `f9d905b972a6ba9778f2bc137a1a9be18d3c0c23` above `75a63251e831e84f08b4130f0f48c20cb9cf6e01`, the [manifest](candidate.json) supplied the exact A, B and C pins. Python 3.14.8 and the [locked dependencies](requirements.txt) passed package and compilation checks. A unique writable test directory avoided a Windows default temporary-directory error observed during a reviewer run. The full isolated suite passed 106 tests and 366 subtests.

Run the project interpreter with `-I BASIL/scripts/verify_candidate.py` from the repository root with complete Git history and a fresh temporary root. The 120-file assembly passed 155 tests and 407 subtests with zero skips. Boundaries, companion, interoperability, alignment and deterministic replay each exited 0. The checks cover provenance, authorization denial, timing, folds, training-only fit, tampering, probability ordering and output promotion refusal. Both read-only code reviews found no outstanding material logic defect.

This is development-only evidence from independently fabricated inputs. It grants no access, partition, clinical, model-training, reporting or release authority. Hosted checks and their enforcement are separate findings. See the [18 decisions](READINESS.md) and [engineering register](STREAM_A.md).
