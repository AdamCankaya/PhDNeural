# BASIL research readiness · 21 December 2026

**Research training, real-patient partitions and release are BLOCKED.** The 30 April 2027 research preview is at risk. The date is unchanged. [A1/A2 assessment and decisions](CLOSURE.md) · [Reproduction guide](README.md) · [#520 amendment](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7904482795) · [#492](https://github.com/AdamCankaya/PhDNeural/issues/492)

**SYNTHETIC · DEVELOPMENT ONLY · INELIGIBLE FOR SCIENTIFIC EVIDENCE** applies to all verification here. No private data or evidence was accessed. The only fully verified P0 item in this candidate is identification of C's synthetic outputs.

## Candidate and independent evidence

Every row below uses this exact candidate. I denotes Agent 4. Peer code is assembled in a temporary directory from Git objects and excluded from the [integration PR](https://github.com/AdamCankaya/PhDNeural/pull/523).

| Owner | Reviewed commit | Interface |
|---|---|---|
| A · Agent 1 | [e1a445f42ed0246ea965e7bee926694a20c88b25](https://github.com/AdamCankaya/PhDNeural/commit/e1a445f42ed0246ea965e7bee926694a20c88b25) | Endpoint, provenance and fixture parent 1.0.0, provisional |
| B · Agent 2 | [cb33b9a18adb7dee4039af357696b08ea745814f](https://github.com/AdamCankaya/PhDNeural/commit/cb33b9a18adb7dee4039af357696b08ea745814f) | Archive 0.2.0, development fold 0.1.0 |
| C · Agent 3 | [403f4ae9ae18256bba9144faa117d9fb6df71aef](https://github.com/AdamCankaya/PhDNeural/commit/403f4ae9ae18256bba9144faa117d9fb6df71aef) | Verified fold and evaluation 1.0.0. Later 83e1271 changed only C's handoff. |
| I · Agent 4 | [f32c9bf7f385015ee3daf83bb8b9245749c10b7c](https://github.com/AdamCankaya/PhDNeural/commit/f32c9bf7f385015ee3daf83bb8b9245749c10b7c) | Research gate 1, P0 1.0.0, pinned checks and independent replay |

Local Python 3.14.8, [exact dependencies](requirements.txt), NumPy 2.5.5, SciPy 1.18.1, scikit-learn 1.10.0, PyTorch 2.16.0 (Linux CPU build in CI), pytest 9.2.0. Compilation and dependency validation passed. Standalone tests passed 49 tests and 88 subtests. The combined suite passed 104 tests and 140 subtests with no skips. **The full command exited 1**. [Hosted branch verification](https://github.com/AdamCankaya/PhDNeural/actions/runs/50877130883) at the listed I commit and [PR verification][ci] at GitHub's test merge b2582361cbdd81421687fc5de8b38787fdb78611 reproduced the refusal. The Docker job passed in both runs. Docker was unavailable locally.

| Independent probe | Result |
|---|---|
| [Source and storage](boundaries.py) | Exit 2. Three prohibited operations accepted. Single mixed clinical or assay rows were rejected in both directions. |
| [Fixture lineage](companion.py) | Exit 2. A rejected 12 substitutions. B accepted altered input and dropped identity and warning. |
| [Endpoint and timing](interop.py) | Exit 0. Canonical digest, three invalid encodings, four missing/null dates, reversed dates and 12 retrospective timing cases checked. |
| [Alignment](alignment.py) | Exit 0. Shuffled synthetic records, outcome alignment, future exclusion, altered receipt, disjoint holdout, fold refit and 13 refusals. |
| [C replay](replay.py) | Exit 0. Two deterministic runs, paired models, probabilities and independent pooled AUROC, Brier and confusion counts. Rejected parent, receipt, fitted state, fold, model-input, summary and publication substitutions. C uses replicated artificial vectors. No statistical inference is possible. |

Two independent read-only reviewers examined the initial shared boundary. Further reviews of the candidate runner and replay prompted additional prediction ancestry and skip tests. Follow-up review of 2518582 and f32c9bf found no outstanding issues in that scope. This does not certify production infrastructure.

## Findings register

| ID and severity | Owner and milestone | Independent disposition and required action |
|---|---|---|
| H1 · High | B, A and I · A1/B1/B2 | **BLOCKED**. [Loader][bl] accepted uniform redesignation. [Splitter][bs] accepted an invented grant even when tested separately. Verify A source parents and deny assertions before use. I's shared entry point refuses all research. |
| H2 · High | B and I · B2/B3 | **BLOCKED**. [Archive][ba] allowed a synthetic reservation under simulated research storage. Reject aliases and foreign roots. Verify protected identities and mount policy separately. |
| H3 · High | I · shared launchers/D1 | **VERIFIED** for [legacy quarantine](../tests/test_p0_legacy.py) and the hosted synthetic service. Default and explicit input routes fail closed. Reassess before re-enabling any workflow. |
| H4 · High | B with A, C and I · B1–C3 | **BLOCKED**. [Projection][bp] loses A identity and warning and accepts altered measurements. The [C bridge][cb] independently rechecks A and B for a single pinned recipe. B must preserve the verified chain before every transformation. |
| M1 · Medium | B with A · A2/B1 | **BLOCKED**. A's [timing specification][at] passed screen tests. B must verify nullable offsets, flags, eligibility and parents in a separate retrospective projection. Do not invent dates. |
| M2 · Medium | A and C · A2/C3 | **VERIFIED** for the pinned [A/C digest][cd]. Sorted ASCII-escaped UTF-8 JSON with default separators and one LF matched the policy. Recheck any B consumer. |
| M3 · Medium | I and repository owner · C2/E1 | **IN PROGRESS**. [CI][ci] now executes and fails on unresolved findings. Repository owner must require both named checks. Settings were untouched. |

## P0 acceptance checklist

Implementation and independent evidence are separate. **VERIFIED** applies only to the named item and candidate. **IMPLEMENTED — VERIFICATION PENDING** denotes an implemented boundary still awaiting broader verification. **IN PROGRESS** denotes incomplete controls. **BLOCKED** denotes a failed check or unmet prerequisite. **NOT STARTED** denotes no implementation evidence.

| # | Owner | Control | Status | Regression and independent evidence | Rationale and next action |
|---|---|---|---|---|---|
| 1 | A | Authoritative data provenance contract | IMPLEMENTED — VERIFICATION PENDING | [A verifier][av] and [parent probes](companion.py) rejected six declaration and six parent changes. | The public contract is pinned. An independent protected replay must bind the actual source. |
| 2 | A | Acquisition and source integrity verification | IMPLEMENTED — VERIFICATION PENDING | [Inventory and audit tests][aa] passed with fabricated responses, restart, checksum and corruption cases. | A reports private reconciliation. Independent access, receipt and storage verification remain due. |
| 3 | A | Clinical label provenance enforcement | IN PROGRESS | [Alignment](alignment.py) rejected unknown and missing outcomes and the target as a feature. [Parent checks](companion.py) rejected label substitution. | Clinical reviewer must adjudicate variants and review exclusions. No fallback or clinical freeze. |
| 4 | B | Dataset and record-level isolation | BLOCKED | [Boundaries](boundaries.py) reproduced uniform redesignation without trusted evidence. | H1. Require A source replay before processing and refuse all caller-provided grants. |
| 5 | B | Mixed-origin cohort rejection | IN PROGRESS | [Boundaries](boundaries.py) rejected one wrong clinical or assay flag in each direction. | Uniform falsification still passes. Verify label and measurement origins independently of flags. |
| 6 | B | Separate preprocessing and cache controls | BLOCKED | [Alignment](alignment.py) rejected foreign transformations. [Boundaries](boundaries.py) reproduced a foreign-root reservation. | H2/H4. Bind transformed state and cache ancestry to trusted roots and reject substituted paths. |
| 7 | B | Patient partition and leakage validation | IN PROGRESS | [Alignment](alignment.py) verified disjoint artificial holdout, grouped replay, shuffled joins, fold membership and validation perturbation. | H1. Approval forgery remains possible. Patient eligibility and partition approval are pending. |
| 8 | C | Model and checkpoint provenance enforcement | IMPLEMENTED — VERIFICATION PENDING | [Bridge][cb] and [replay](replay.py) rejected swapped fitted state, payload and receipt. [C tests][ct] denied reloading. | The present interface is memory-only. Reverify after B changes. No research checkpoint intake is approved. |
| 9 | C | Prediction and evaluation isolation | IMPLEMENTED — VERIFICATION PENDING | [Replay](replay.py) checked fold and prediction parents, participants, class order, both models, cross-run substitution and pooled metrics. | C synthetic replay passed. H4 must be retested from B through evaluation after the new handoff. |
| 10 | C | Synthetic output identification | VERIFIED | [C tests][ct] and [independent replay](replay.py) verified warnings, development-only origin and ineligibility in receipts, metrics and restricted metadata. Altered metadata and release attempts failed. | Accepted for C 1.0.0 outputs in this candidate only. Reopen on interface change. D1/D2 release protection is separate. |
| 11 | I | Storage and permission isolation | BLOCKED | [Storage tests](../tests/test_p0_storage.py) rejected bad identities, roots, symlinks and traversal. H2 reproduced in B. | An authorized infrastructure owner must verify separate identities, storage ACLs, temporary space and both access directions. |
| 12 | I | Docker environment isolation | IN PROGRESS | [Hosted isolation][ci] exercised a clean smoke image and argument, environment, foreign mount, UID and substituted root denials. | Synthetic service passed. A separate protected environment with audited mounts and credentials remains unavailable. |
| 13 | I | Automated contamination rejection CI | IN PROGRESS | [Workflow](../../.github/workflows/basil-p0.yml) ran mandatory combined checks. [Guard tests](../tests/test_p0_interop.py) cover omissions and skipped results. | M3. CI rejected H1/H2/H4. Require both jobs in branch rules separately and test B retrospective integration. |
| 14 | I | Research authorization gate | IN PROGRESS | [Gate tests](../tests/test_p0_gate.py) rejected forged approvals, evidence gaps and substituted derivatives. | The denial path is enforced. Independent trust service, approved evidence and protected deployment do not exist in this candidate. |
| 15 | I | Research report and publication protection | IN PROGRESS | [Legacy tests](../tests/test_p0_legacy.py) and [interop tests](../tests/test_p0_interop.py) denied demo routing and forged reports. | H3 quarantine passed. D1/D2 need governed research-only aggregate import and independent export review. |
| 16 | I | End-to-end research integrity audit | IN PROGRESS | [Gate](../src/integrity/gate.py) emits a sanitized machine-readable denial. [Replay](replay.py) verifies synthetic ancestry. | A private immutable per-run audit and evidence retention service still need infrastructure and independent review. |
| 17 | I + reviewer | Independent verification completed | BLOCKED | [Candidate][ci] reproduced the B failures independently. Two read-only reviews checked Integration controls and follow-up fixes. | Repeat on the remediated commits and authorized infrastructure. E1 requires fresh independent reproduction. |
| 18 | I + A/B/C | All five mandatory conditions satisfied | BLOCKED | [Combined CI][ci] failed acceptance. Engineering, institutional and scientific decisions remain separate. | No P0 sign-off, real partitions, training, scientific reporting or release. All conditions must pass together. |

## Preview decisions

| Area | Status | Accountable decision or evidence |
|---|---|---|
| Access and permitted storage | BLOCKED | Institution and investigator must record permissions, ethics, retention and disclosure decisions. See [closure](CLOSURE.md). |
| Dataset integrity, provenance and eligibility | BLOCKED | A must enable authorized independent verification. B must resolve H1, H4 and M1 before any projected cohort. |
| Endpoint and partition freeze | BLOCKED | Investigator, clinical reviewer and supervisor must approve retrospective scope, labels and policy. B must demonstrate participant isolation under that policy. |
| Train-only preprocessing and partition integrity | IN PROGRESS | B synthetic alignment passed. Trusted membership and storage are unresolved. |
| Model implementation and evaluation | IMPLEMENTED — VERIFICATION PENDING | C's fixed synthetic comparison and metric replay passed. Recheck after the new B contract. |
| Statistical validity | BLOCKED | Investigator and supervisor must fix estimand, class support, holdout, precision, uncertainty and permitted claims before evaluation. |
| Reproducibility | IN PROGRESS | I reproduced synthetic runs. A protected source replay and E1 independent reproduction remain outstanding. |
| Dashboard and reporting | NOT STARTED | I owns the D1/D2 research aggregate interface. Legacy reporting is quarantined. No research rendering accepted. |
| Publication eligibility | BLOCKED | I and release authority must verify an eligible traceable aggregate and disclosure permission. |
| Independent verification and P0 | BLOCKED | I and independent reviewer must repeat all failing and affected checks. No blanket acceptance. |

All five mandatory conditions remain open. H2 blocks full isolation. H1/H4 block trusted provenance and zero contamination. Failed rejection tests block CI acceptance. Scientific, institutional, infrastructure and independent evidence remain outstanding for the research and release gate.

[ci]: https://github.com/AdamCankaya/PhDNeural/actions/runs/50877139710
[av]: https://github.com/AdamCankaya/PhDNeural/blob/e1a445f42ed0246ea965e7bee926694a20c88b25/BASIL/src/data/adapters/brca/fixture_parent.py#L26
[aa]: https://github.com/AdamCankaya/PhDNeural/blob/e1a445f42ed0246ea965e7bee926694a20c88b25/BASIL/tests/test_brca_research_audit.py
[at]: https://github.com/AdamCankaya/PhDNeural/blob/e1a445f42ed0246ea965e7bee926694a20c88b25/BASIL/experiments/brca/SOURCE_BINDING.md
[bl]: https://github.com/AdamCankaya/PhDNeural/blob/cb33b9a18adb7dee4039af357696b08ea745814f/BASIL/src/data/adapters/brca/research_loader.py#L101
[bs]: https://github.com/AdamCankaya/PhDNeural/blob/cb33b9a18adb7dee4039af357696b08ea745814f/BASIL/src/data/splitting/brca.py#L184
[ba]: https://github.com/AdamCankaya/PhDNeural/blob/cb33b9a18adb7dee4039af357696b08ea745814f/BASIL/src/data/splitting/private_archive.py#L21
[bp]: https://github.com/AdamCankaya/PhDNeural/blob/cb33b9a18adb7dee4039af357696b08ea745814f/BASIL/src/data/adapters/brca/provisional.py#L33
[cb]: https://github.com/AdamCankaya/PhDNeural/blob/403f4ae9ae18256bba9144faa117d9fb6df71aef/BASIL/src/models/brca_bridge.py#L33
[ct]: https://github.com/AdamCankaya/PhDNeural/blob/403f4ae9ae18256bba9144faa117d9fb6df71aef/BASIL/tests/test_brca_model_provenance.py
[cd]: https://github.com/AdamCankaya/PhDNeural/blob/403f4ae9ae18256bba9144faa117d9fb6df71aef/BASIL/src/models/brca_provenance.py#L30
