# Current A1/A2 integrated verification

> **2 January 2027 - A1 formal acceptance ON HOLD.** Adam deferred sign-off pending qualified independent human review. Engineering evidence stands. Continue A2 preparation and synthetic checks only. No protected replay, endpoint freeze or research authorization. The [current decision and restart criteria](READINESS.md) supersede earlier scheduling and status notes below.

## A2/B1/B2 successor candidate - 29 December 2026

This candidate extends the historical verification below. The earlier hosted results apply only to their original inputs. The endpoint remains provisional and the [five mandatory conditions](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7904482795) still apply.

| Owner | Pinned public input | Boundary |
|---|---|---|
| 01 Atlas | [#594](https://github.com/AdamCankaya/PhDNeural/pull/594#issuecomment-8177041916) at 91b32d907a7bd8d6cd1a81f7066266af57871867 | Eight paths. Preserve UUID-first selection before timing exclusion. |
| 02 Ada | [#595](https://github.com/AdamCankaya/PhDNeural/pull/595#issuecomment-8177699585) at fe5153375735153256537a76686ff59d6fb51071 | Twelve paths. Preserve the selected tuple and provenance of the entire fabricated candidate set. |
| 03 Max | [#596](https://github.com/AdamCankaya/PhDNeural/pull/596/commits/4d5c2669ff91eef4761f534090111ca7a6929b5e) at 4d5c2669ff91eef4761f534090111ca7a6929b5e | Seven paths. Verify live issuance before independent reconstruction. Require exact-head review and owner confirmation before acceptance. |

The latest [B refusal](https://github.com/AdamCankaya/PhDNeural/actions/runs/52469676134/job/162318038768) and [C refusal](https://github.com/AdamCankaya/PhDNeural/actions/runs/52470888325/job/162322017909) occurred before tests against the older pins. The [C review](https://github.com/AdamCankaya/PhDNeural/actions/runs/52470888127/job/162322016242) exhausted quota without a verdict. The combined gate requires the named R12 upstream binding case as well as cross-track replay. Archived projections remain unassigned and cannot enter B2 or C. External source completeness and research approval remain open.

The three historical failures stopped at [endpoint.md](https://github.com/AdamCankaya/PhDNeural/actions/runs/52449402352/job/162251524804), [b_provenance.py](https://github.com/AdamCankaya/PhDNeural/actions/runs/52467955171/job/162312436236) and [brca_bridge.py](https://github.com/AdamCankaya/PhDNeural/actions/runs/52467920263/job/162312324214). The predecessor pins correctly refused divergent inputs. Keep the existing recovery chains and require unchanged historical owner blobs at 717af58fa2c43d03a6e8129c94346f6261687b8e. Check exact successor parents, path sets, statuses and content. Only the historical base or the corresponding reviewed content may supply an inherited input. A newly proposed file cannot displace an unrelated file.

Run the locked Python interpreter with `-I BASIL/scripts/verify_candidate.py` from a clean, full-history checkout containing all pinned Git objects. Require the complete synthetic suite, fail-closed rejection tests, all six probes and separate hosted isolation checks. Any changed head, missing object or divergent path requires reconciliation before acceptance. After authorized integration verify the actual main revision again. This candidate does not authorize protected replay, clinical use, endpoint freeze, partitioning research data, training research models, holdout access or release.

## Hosted verification · 24 December 2026 UTC

[Recorded disposition](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8021033261) for [548702d](https://github.com/AdamCankaya/PhDNeural/commit/548702d9ae6621ff1f87b627de47211b06585ef2). [Push](https://github.com/AdamCankaya/PhDNeural/actions/runs/51509535418/job/159187383381) and [PR rehearsal](https://github.com/AdamCankaya/PhDNeural/actions/runs/51509543758/job/159187407511) each rebuilt 151 files and passed 235 tests, 532 subtests, no skips and six probes. Both valid controls passed. Missing, empty, synthetic and unknown origins failed closed offline and on restart (8/8) without repair. [Push isolation](https://github.com/AdamCankaya/PhDNeural/actions/runs/51509535418/job/159187383006) and [PR isolation](https://github.com/AdamCankaya/PhDNeural/actions/runs/51509543758/job/159187407150) passed. The Windows project suite passed 339 tests and 486 subtests. Two technical audits left no High/Medium implementation findings in that scope.

The PR test merge `d4f19761073bc0254d02fabd5461f448cc750762` joined 7c0466b and 548702d. A fresh merge-tree comparison reproduced `37efb2bc69b7add528c27882bf4280902c82c65e`. Main and manifest baseline fbc09cf share BASIL tree `f06ab537b3a9c4d17de7b4c05e1cd32aca84d2ed`. The historical failed job below is superseded for this candidate. After landing verify actual main, immutable source pins and contracts, test scope, contamination probes, both control paths and Docker isolation again. Do not repin for reporting-only changes.

[Manifest](candidate.json) now pins the [reviewed Atlas correction](https://github.com/AdamCankaya/PhDNeural/pull/556#issuecomment-8020416310). Runner and pin tests match the local rehearsal below. The parent baseline remains fbc09cf. Latest main at verification, [7c0466b](https://github.com/AdamCankaya/PhDNeural/commit/7c0466b85024526f84eb38ba2ebbc383ad1de287), still has the identical BASIL tree. Its new reviewer policy applies. Recheck successor PR heads for hosted results and required reviews. Do not substitute the local trial for those checks.

## A1 independent retest · 24 December 2026 UTC

**Synthetic development evidence only. Ineligible for scientific results.** The [hosted combined job](https://github.com/AdamCankaya/PhDNeural/actions/runs/51233494723/job/158252337387) and an independent Windows rerun of `5c68cb93884562edbfec418246432da726cb24e1` with A `abb09009d72a1e7a171857365fd17c45d2f7d3a9` both failed only receipt_origin, accepting or rewriting eight altered origins. The hosted [container check](https://github.com/AdamCankaya/PhDNeural/actions/runs/51233494723/job/158252337065) passed on that earlier head. The local Docker Linux engine pipe was unavailable. No protected host was inspected.

[Earlier two-file trial](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7985767434) passed 234 tests and 532 subtests. This separate local trial committed the candidate to `verification/a1-rehearsal-04` at `ac95bd1f89117c9f60f77c2274fcb14b9edc42e8` (tree `d38ea163d22becec7bd39601b95db0d7b38ffc14`). It used the full scoped recovery delta from `1ed142a128df182ca0daec5a51eeb42b797e0f13` through abb0900 to [A 9aa7961](https://github.com/AdamCankaya/PhDNeural/commit/9aa79615fac5a21e0a1edcc88379a4e1fab69ccf), both exact sole-parent checks, unchanged B, C and contract pins below, and #523 as its parent baseline. The Git tree for BASIL at fbc09cf and observed main `5a49a04266a201cb06839fedafa649fdfddd0e20` was identical (`f06ab537b3a9c4d17de7b4c05e1cd32aca84d2ed`). Main changed reviewer instructions, prompt and workflow outside that tree. No claim of hosted or current-main execution follows.

- Windows project Python 3.14.8. pip check, compilation, continuity and governance validation passed (11 pending). Ruff unavailable. Full `.venv/Scripts/python.exe -m pytest -q --tb=short --maxfail=3` passed 339 tests and 486 subtests. Targeted pin checks passed 68 tests after correcting a new test double that omitted the existing checkpoint parents.
- `.venv/Scripts/python.exe -I BASIL/scripts/verify_candidate.py` reconstructed 151 files and passed 235 tests and 532 subtests, no skips. One additional negative parent-chain regression explains the increase. All six probes returned zero, including provenance, contamination, aligned folds, training-only fit, deterministic paired evaluation, promotion refusal and [receipt denial](receipt_origin.py). Offline and restart accepted valid controls. Each denied missing, synthetic, empty and unknown origin without fetch or receipt rewrite.
- SHA-256 of canonical Git blob bytes for assay.py changed from `c8ce3a408465ef73492b353f235c68db8693d969dc77c60afde7293dcabbf5f1` to `5fd0f67cabed90f1a2dd452358714562bcbdbe6aa855111f5175c73a4f52a793`. These are software fingerprints only. Never update historical receipts in place or substitute a new digest for acquisition evidence.
- Independent read-only safety and test-coverage audits of the rehearsal found no High or Medium defects. Positive parent handling is exercised by the integrated replay and the existing recovery test. This establishes neither formal GitHub review nor historical source validity.
- [Current coordination and disposition](READINESS.md) · [private worksheet instructions](A1_REVIEW_PACKET.md). Review the exact Atlas head, verify both ancestor checks, rerun the formal candidate and require exact hosted results before closing the failure.

## Historical mandatory replay · 23 December 2026 UTC · BLOCKED

**Independently fabricated inputs only. No patient-derived data or scientific output.** [Integration](https://github.com/AdamCankaya/PhDNeural/commit/0d970f730af444fc989c148631152beefc3237f3) on main `fbc09cf79fa6f9ffd9e3459f69f633a21451ec5a`, prior controls `5c6b81519bf0f48afb8a463e8e0880eea12999f0`. The [manifest](candidate.json) fixes the A and B overlays, landed C, governance and original baseline. A `abb09009d72a1e7a171857365fd17c45d2f7d3a9`, B `45733ec0a79fd0c9116429bd5f4ba286f30a656d`, C `f4e1d569a6756f944e326c7b441f17be4c56b50b`. Both pending overlays require their exact landed parent, checkpoint and scoped paths. C replay 1.1.0 uses c-completion/1 with the 1.0.0 fold contract. Supersedes earlier run counts below.

- Windows, project Python 3.14.8, pytest 9.2.0, NumPy 2.5.5, scikit-learn 1.10.0, torch 2.16.0. Pinned interpreter and package verification, pip check, compileall and continuity passed. Offline governance had 0 errors, 11 pending and three review paths.
- Full checkout suite `-m pytest -q --tb=short --maxfail=3` passed 338 tests and 486 subtests. Isolated `-I BASIL/scripts/verify_candidate.py` assembled 151 files, passed 232 tests and 500 subtests with no skips, then **exited 1**. Five probes passed. Only receipt_origin failed. All eight altered A origins were accepted or rewritten. Atlas owns the correction. CI must stay red until it passes.
- [A to B](../tests/test_p0_ab_boundaries.py) and [B to C](../tests/test_p0_bc_boundaries.py) passed eight tests plus six subtests. An initial one-fold four-class fixture could not exercise the binary evaluator. Corrected to paired binary folds with a positive control and retained the independent four-class model check. Two read-only audits rechecked reviewed parent enforcement after correction. No remaining material finding on that change.
- [B handoff](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7977036094) and [Sage follow-up](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7976641278) remain distinct. A local receipt alone cannot prove independent custody. Retain R11–R21 and the [milestone actions](READINESS.md). No parity claim for an untested successor. Check hosted container results on the exact PR head separately.

## Historical post-merge candidate · 23 December 2026 UTC

[2b37104e4f6a43f67fdf6b4b3feb542e78b87740](https://github.com/AdamCankaya/PhDNeural/commit/2b37104e4f6a43f67fdf6b4b3feb542e78b87740) joins be5c2a270cfd28691dadd2be14220f1f147718a0 with [main 13b9dc3](https://github.com/AdamCankaya/PhDNeural/commit/13b9dc3c31ba4c635976abb182bb73326e0e2390). #560 records receipt only. #561 landed the exact C pin. The [manifest](candidate.json) remains unchanged. It pins the 1.0.0 summary, with additive C replay 1.1.0 identified by the same source commit. No new A or B implementation was available.

In the locked environment below, dependency validation, compilation and continuity passed. Governance returned no errors and 11 pending items. Standalone pytest passed 280 tests and 480 subtests with no skips. The C extension is now included in standalone discovery. The combined suite and original five independent probes passed, including deterministic paired evaluation. The sixth again accepted or rewrote all eight altered origins. Overall exit 1. The public [owner correction request](https://github.com/AdamCankaya/PhDNeural/pull/556#issuecomment-7975421543) remains blocking. Do not import private data or weaken the probe. Earlier totals below apply to the named historical candidate.

22 December 2026 UTC · Agent 04 · **Synthetic software verification only. Research blocked.**

[Acceptance decisions](CLOSURE.md) · [18 items, five conditions and findings](READINESS.md) · [Seven engineering items](STREAM_A.md) · [Machine-readable pins](candidate.json)

## Historical source identities

| Input | Full commit | Relationship |
|---|---|---|
| Integration source | 9fd2040465e3c1c31518598e6fc8f66265ac13d1 | Actual #523 branch before refresh. Git contains #553 f5a6ad15f7246f2eb2cb1acfead452dccac866d3 with an identical tree. The earlier PR metadata reported parent 75a6325. |
| Main | 30cd37443b58d1d5abb86eb2a3080ea2c175ad7b | Main through #554. Common ancestor with Integration fb43ec0964ef684ffcb5f6e2d901d370a86300a6. |
| Reconciliation | ad4760a8283550975b357f135cfe4ebc207a0243 | Two parents in that order. Tree 63b6e67822c3e0dc6ff0fa3ccab92c0794a0d9cb. No role records, peer branches or project checkpoints replaced. |
| A | abb09009d72a1e7a171857365fd17c45d2f7d3a9 | [#556](https://github.com/AdamCankaya/PhDNeural/pull/556) on 1ed142a128df182ca0daec5a51eeb42b797e0f13. Retains merged #519 9cce3e6dd25daee856235e51484beb0041553807. Auxiliary brca-recovery/1. |
| B | 4472be7c426c5d558656b3f75d020d0ad28c324a | #522 merged at 2cf410a. No later B handoff used. |
| C | f4e1d569a6756f944e326c7b441f17be4c56b50b | [#561](https://github.com/AdamCankaya/PhDNeural/pull/561) on 30cd374 after #521 4ceba33d43ea62dffefa6e5de96f33f7e5ad4478. Additive replay 1.1.0 and c-completion/1. A, B and summary interfaces remain 1.0.0. |
| Independent methods | 973f46aa0276a4b1bdcc11a89e98eb9b9f79ae61 | #555 after #533 ef15c02cb1c5f2fcbfe2d7853cfc98017ee2e006. Read-only methods review, outside the execution manifest. |
| Integration verification | 11d0bdf67e6925fba07356b460f36d3d356e6468 | Exact synthetic runner and tests. Preserve full Git history. A green PR for a source branch cannot establish the combined result. |

## Reproduction and independent observations

Use a clean isolated checkout, fetch full history including the published A/B/C branches and inspect each exact object. Install [the lock](requirements.txt) with the CPU wheel for the platform. No acquisitions, mounts, private manifests or external credentials. On Windows run from the repository root with the project interpreter.

~~~powershell
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m compileall -q BASIL/src BASIL/scripts BASIL/tests BASIL/verification
.\.venv\Scripts\python.exe BASIL/scripts/validate_agent_continuity.py
.\.venv\Scripts\python.exe BASIL/scripts/validate_governance.py --base 30cd37443b58d1d5abb86eb2a3080ea2c175ad7b
.\.venv\Scripts\python.exe -m pytest -q --tb=short --maxfail=3
.\.venv\Scripts\python.exe -I BASIL/scripts/verify_candidate.py
~~~

Windows, CPython 3.14.8, pytest 9.2.0, NumPy 2.5.5, SciPy 1.18.1, scikit-learn 1.10.0, PyTorch 2.16.0. A first collection raced dependency installation and stopped on missing scikit-learn. The completed fresh environment passed pip and the exact version gate. A symbolic base failed the governance check as designed. The full immutable base above resolved it. Parallel reviewers encountered Windows temp directory permission errors. The parent reran with dedicated temporary storage and cache disabled.

| Evidence | Result and interpretation |
|---|---|
| Original #553 branch tree | Standalone 106 tests and 366 subtests. The original five probes passed again. See [historical run](A_CHECKPOINT_REVIEW.md). |
| New A acquisition evidence | A standalone overlay of #556, #555 and #557 passed 46 A1/A2 tests and 44 subtests including one synthetic backup/restore test with four subtests. Sage's nine calculation tests and Atlas review script passed, including 16 permitted codes and 17 refusals. No real snapshot or clinical truth was verified. |
| Integration regression | The first recovery replay (1246ab0) failed one endpoint-card alignment test because the isolated bundle omitted endpoint.md. Added only the pinned card, checked divergent content and tested inherited, missing, conflicting and already landed files. 35f963e passed 272 tests and 468 subtests locally, then 176 and 451 combined and five probes. |
| Current exact candidate | Standalone 274 tests and 468 subtests passed. Pinned replay 184 tests and 463 subtests passed. No skips. All five original probes passed including C completion, receipt tampering, class order, deterministic repeat and independently recomputed within-fold pair counts. A sixth mandatory probe failed 8/8 receipt-origin denials. Combined exit 1, acceptance BLOCKED. |
| Independent reviews | First pair confirmed the upstream origin gap and identified missing coverage of the successor merge path. The added tests exercise exact inherited blobs, deletion, competing owners and already landed pins. Second pair found no other material issue within Integration. The upstream defect remains High. Added C-specific ownership coverage and reran. Technical review does not constitute maintainer approval. |
| CI and enforcement | [Mandatory combined P0](https://github.com/AdamCankaya/PhDNeural/actions/runs/51033966870/job/157564879113) independently failed on all eight receipt origins after the same 184 tests and 463 subtests passed. [Container isolation](https://github.com/AdamCankaya/PhDNeural/actions/runs/51033966870/job/157564878583), [unit and continuity](https://github.com/AdamCankaya/PhDNeural/actions/runs/51033966923) passed. No local Docker daemon was available. Hosted synthetic mount denial cannot certify a patient host. [M3 is open](CI_ENFORCEMENT.md). |

Counts overlap. The standalone suite exercises the Integration checkout, including the main versions of A and C. The intentionally narrower combined suite reconstructs the listed successors from tracked source, tests, contracts and allowlisted fixtures. It refuses substituted revisions and peer ownership conflicts and fails on skipped or deselected mandatory tests. Each probe also gates the final exit code.

## Newly reproduced acquisition defect

[Reported to Atlas](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7946505603). At the inherited assay acquisition boundary, a valid fabricated receipt was first replayed as a positive control. Only the origin was then removed or set to synthetic, empty or unknown. Both offline and restart paths returned verified receipts. The [mandatory independent probe](receipt_origin.py) runs all eight cases and refuses to fetch replacement data. A separate retained parent could detect later changes. That does not justify accepting contradictory origin before first use. No actual participant contamination is inferred.

Atlas owns first-use validation. Require positive controls and explicit rejection without fetch or rewrite, a reviewed source revision, independent repinning and a complete clean local and hosted rerun. Real-data replay remains subject to the [protected procedure](CLOSURE.md).
