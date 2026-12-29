# Agent 03 handoff

## Identity

Agent: 03
Updated: 2026-12-29T18:43:55Z
Role: 03 — BASIL | Machine Learning & Model Evaluation
Status: ACTIVE. Max (C) received investigator reassignment after the previous execution stopped. Manual custody of C and its records continues. No delegation, automatic dispatch or release.

## Assignment

Milestone: C1 two fixed models, C2 paired synthetic execution, C3 evaluation under [#492](https://github.com/AdamCankaya/PhDNeural/issues/492). Preserve [#520](https://github.com/AdamCankaya/PhDNeural/issues/520) custody and synthetic restrictions.

## Revision

Branch: docs/continuity-agent-03
- [#562](https://github.com/AdamCankaya/PhDNeural/pull/562) owns these records. Recovery parent ed416337ee4def4181205d393d14044c487e6c40. Resolve current PR checks on GitHub.
- [#521](https://github.com/AdamCankaya/PhDNeural/pull/521) and [#561](https://github.com/AdamCankaya/PhDNeural/pull/561) merged. C source f4e1d569a6756f944e326c7b441f17be4c56b50b on historical feat/brca-c-synthetic-replay. Use #596 for the current implementation.
- [#596](https://github.com/AdamCankaya/PhDNeural/pull/596) feat/brca-c-live-issuance at 4d5c2669ff91eef4761f534090111ca7a6929b5e on main 717af58. Initial six-copy fix 8215e13. No local-only implementation dependency.

- R13 refusal checks and contract in feat/brca-c-r13-companion at 7b8cb7a18d489ccb0acc238e5fee64c936d630a8, based on #596. Check remote availability before reuse. This revision is outside the #599 pins.

## Progress

- [Original factual briefing](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8081371794) delivered to 04 at 7c0466b. Preserve it before sealing. [SAP reconciliation](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8081415252) [received by Sage](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8081437633) with R19 and R20 still open, and [decision inputs](https://github.com/AdamCankaya/PhDNeural/pull/558#issuecomment-8081427782) to Clara.
- [C boundary evidence](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8081415977) returned to Sentinel, [Atlas](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8081426731) and [Ada](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8081427256). No changes to model code, approvals, protected sources or shared configuration.
- [GOV-2026-001](https://github.com/AdamCankaya/PhDNeural/pull/535#issuecomment-7937022248) and [Commons](https://github.com/AdamCankaya/PhDNeural/pull/535#issuecomment-7946399679) previously acknowledged. [Iris review](https://github.com/AdamCankaya/PhDNeural/pull/574#issuecomment-8081322515) and [charter review](https://github.com/AdamCankaya/PhDNeural/pull/585#issuecomment-8081323009) concern proposals only.

- [Iris review delta](https://github.com/AdamCankaya/PhDNeural/pull/574#issuecomment-8102909494) covered integrated #574 and #589 at f2b2b33 and the #590 draft at 76661e0. Model implementation stays with 03. Live operation remains blocked.
- [Merged governance ACK](https://github.com/AdamCankaya/PhDNeural/pull/591#issuecomment-8173944593) and [C handoff](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8177326375) verified. B-to-C/1.0.0. C synthetic evidence 1.2.0. B verifies live parents before C replay.

## Verification

- #596 Windows project Python 3.14.8. 412 tests and 727 subtests passed. Compilation passed. Two audits found no actionable issues. Ruff unavailable.
- Isolated A 91b32d9 + B fe51533 + C 4d5c266 synthetic projection passed 47 tests, 93 subtests, companion and paired replay. The small C fixture does not satisfy the proposed A2 support floor. B and C check four original issued folds and all six copies per fold. Use the model contract's independent reproduction commands.

- R13 branch passed 414 tests, 756 subtests, compilation and two read-only audits. Isolated #597 b51f11a + #595 fe51533 with the C changes passed 40 tests and 84 subtests. Confirmed the 116 stop, 4/4/5 fold cases and pre-refit rejection of 26 mismatched bundles. The existing four-fold recipe still passes.

## Dependencies

02 owns issuance. Ada independently confirmed 4 originals and 24 refusals at 8215e13 (#520 comment 8177787900). Max repeated at 4d5c266. Independent confirmation of this head is pending. 01 owns A2. 04 owns pins, combined P0 and shared configuration. 05 coordinates R19/R20 and qualified statistical review. 07 coordinates human decisions. Synthetic compatibility inputs are A 91b32d9, B fe51533 and C 4d5c266 (model contract 1.0.0, synthetic revision 1.2.0). These are the owner inputs in #599.

## Blockers

[#599](https://github.com/AdamCankaya/PhDNeural/pull/599#issuecomment-8195955317) e4d1c46 passed combined P0 and exact-head review. The original #596 owner job used older pins. The separate R13 companion needs verified source and receipt evidence. R12 chronology, R13 support and R19/R20 remain provisional. No research authorization.

## Restrictions

**SYNTHETIC · DEVELOPMENT ONLY · INELIGIBLE FOR SCIENTIFIC EVIDENCE**. No patient access, real reservation, protected holdout use, research fitting, dispatch, scientific authorization, merge or release.

## Next action

Action: Check publication, custody and #520 after 8195396268. Run .venv/Scripts/python.exe -m pytest -q --tb=short --maxfail=3 BASIL/tests/test_brca_model_integration.py -k r13 on the R13 branch. Obtain 02/04 agreement on the source, complete axes and per-scenario receipt before paired replay. Keep unassigned archived projections excluded.

## Recovery

Verify explicit reassignment or release and receiving custody first. Read current AGENTS.md, registries, protocols, matrices, recovery runbook, checkpoint and all three role records. Check worktrees, jobs, branches, HEAD, diffs and open requests. Preserve all edits and prior PRs. Never reset or duplicate registration. On recovery run `git check-ignore -v -- .deepseek_triage.log` and `git ls-files -- .deepseek_triage.log` in the target checkout. Require an ignore match and no tracked entry before qualifying triage. The local exclude does not travel with a clone. See [decision history](DECISIONS.md).
