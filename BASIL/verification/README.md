# BASIL candidate verification

## Current overlay and additional denial

Consult [the integrated replay](INTEGRATED_REPLAY.md) before using historical totals below. #556 and #570 supply exact A and B overlays. The C successor #561 is already in the integration baseline. Check both A links (9aa7961 to abb0900 to 1ed142a). The runner verifies each parent and earlier checkpoint, the original owner paths and inherited blob identities. Only the exact original peer files can be replaced by their respective reviewed overlay. Already merged successors must match every pinned file. The A endpoint card accompanies its schema. C replay 1.1.0 adds completion evidence and within-fold diagnostics while retaining the 1.0.0 summary. The independent receipt probe is mandatory. Any accepted or rewritten falsification blocks the combined run even if all pytest cases pass.

[Current readiness](READINESS.md) · [A1/A2 decisions](CLOSURE.md) · [Agent 4 continuity branch](https://github.com/AdamCankaya/PhDNeural/tree/docs/continuity-agent-04/BASIL/docs/agents/agent_04)

This workflow assembles reviewed Git objects from explicit A, B and C commit IDs into a fresh temporary directory. It does not check out or modify peer branches. Review `candidate.json` and each referenced contract before treating a result as relevant. Update hashes only after review and coordination on issue #520. The candidate still requires compatible A/B/C APIs. A green unit-test job alone does not establish P0 acceptance.

For the reviewed B update, the runner compares each track to the pinned common base or the exact inherited governance revision c29347ed81eded09c958b183931fb6f0495f5772. That revision added continuity documentation, rules and their validator and tests. It introduced no research implementation. Only descendants use this baseline. Review ancestry and changed files before any baseline update. Competing track edits still stop assembly. A passing branch run does not test a conflicted PR merge.

## Environment and commands

Use the repository instructions in `AGENTS.md`. The CI environment is Ubuntu 24.04 with Python 3.14.8 and exact dependencies from this directory's `requirements.txt`. Install with pip using the Linux CPU wheel index for PyTorch, then run `python -m pip check`. Do not use unpinned upgrades in acceptance runs.

Run these commands from the isolated worktree root on Windows with the project interpreter.

```powershell
.\.venv\Scripts\python.exe -m pip install -r BASIL/verification/requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m pytest -q --tb=short --maxfail=3
.\.venv\Scripts\python.exe -m compileall -q BASIL/src BASIL/scripts BASIL/tests
.\.venv\Scripts\python.exe -I BASIL/scripts/verify_candidate.py
```

The candidate uses committed objects from HEAD. Commit reviewed pins and probes on an isolated branch before verifying a changed candidate. A dirty candidate.json is rejected. The candidate command requires the configured base and all three 40-character commit objects to exist locally. It rejects overlapping peer ownership and assembles only allowed source and JSON contract files. It runs `pip check`, then isolated tests with the mandatory suite plugin, user site disabled and external plugin auto-loading disabled, no skipped mandatory cases, and the named synthetic replay. Its final integrity acceptance can intentionally fail while a peer incompatibility or required control remains unresolved. Record full candidate SHA values, Python and dependency versions, command, exact test counts and failure reason. Do not interpret failure as permission to relax checks.

## CI and container checks

The `BASIL P0 integrity` workflow has a required combined synthetic candidate job and a Docker isolation job on Ubuntu 24.04. The latter builds only the synthetic smoke service and checks its marked output plus explicit refusals for untrusted arguments, environment, foreign mounts, root identity and substituted storage. Normal startup must exit successfully. Each negative invocation must exit with 2 or 64 and the explicit P0 refusal message. Confirm both jobs ran on the exact PR head. Repository owners must configure both checks (`Mandatory combined BASIL P0` and `Synthetic container isolation`) as required in branch protection or rulesets. On 21 December 2026, a read-only check found main protected but no required status checks enabled. The applicable rules endpoint returned an empty list. The workflow alone cannot prevent merging an unchecked revision. The repository owner must enable both checks and confirm that an absent or failing check blocks merging. No protection setting was modified.

To verify enforcement, inspect `gh api repos/AdamCankaya/PhDNeural/branches/main/protection/required_status_checks` and `gh api repos/AdamCankaya/PhDNeural/rules/branches/main`. Check both job names in the effective rules. Access errors or incomplete results leave enforcement unverified.

Docker Compose configuration can be inspected with `docker compose -f BASIL/docker-compose.yml config --quiet`. A configuration check alone cannot establish isolation. When Docker is unavailable locally, rely on the actual hosted isolation job and report the local limitation. Never point a demo at patient or private data. The fixtures and CI inputs are fabricated controls.

## Reading a result

The positive demonstration is synthetic software evidence. It cannot approve an endpoint, data use, a partition, a research run or a publication. An intentional P0 rejection means acceptance remains blocked. Before reporting acceptance, independently reproduce relevant attacks across dataset and record origin, labels, parents, checksums, transformations, folds, model, predictions, metrics, manifests, exports and storage boundaries. Verify the shared endpoint digest, retrospective timing contract, participant and feature order, class-probability alignment, deterministic replay and reporting eligibility against the pinned peer revisions. Include adversarial cases separate from the implementer's fixtures.

Independent verification must use a fresh candidate and synthetic-only fixtures. Report exact hashes, versions, commands, test outcomes and unresolved findings. Separate engineering implementation, independent verification, clinical endpoint review, investigator decisions, institutional authorization and research-release authorization. The research gate stays closed until every mandatory evidence source is verified. In particular, actual mount permissions and runtime identities may require an authorized environment review beyond a Compose configuration check. Do not claim that a mock or synthetic test proves permissions on existing patient storage.
