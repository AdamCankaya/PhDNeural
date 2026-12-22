# BASIL research readiness · 22 December 2026 UTC

**Research training, real-patient partitions and release are BLOCKED.** The 30 April 2027 research preview is at risk. The date is unchanged. [A1/A2 assessment and decisions](CLOSURE.md) · [Reproduction guide](README.md) · [#520 amendment](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7904482795) · [#492](https://github.com/AdamCankaya/PhDNeural/issues/492)

**SYNTHETIC · DEVELOPMENT ONLY · INELIGIBLE FOR SCIENTIFIC EVIDENCE** applies to all verification here. No private data or evidence was accessed. Two items are verified within the current development-only boundary. Both must be rechecked if that boundary changes.

## Candidate and independent evidence

Every row below uses this exact candidate. I denotes Agent 4. Peer code is assembled in a temporary directory from Git objects and excluded from the [integration PR](https://github.com/AdamCankaya/PhDNeural/pull/523).

| Owner | Reviewed commit | Interface |
|---|---|---|
| A · Agent 1 | [c64326d63dfc06e4159bded1ce9c6f2ec29d7204](https://github.com/AdamCankaya/PhDNeural/commit/c64326d63dfc06e4159bded1ce9c6f2ec29d7204) | Endpoint, provenance and fixture parent 1.0.0, provisional |
| B · Agent 2 | [4472be7c426c5d558656b3f75d020d0ad28c324a](https://github.com/AdamCankaya/PhDNeural/commit/4472be7c426c5d558656b3f75d020d0ad28c324a) | Archive and development fold 1.0.0. First-parent 2473e05, governance parent c29347e. All 21 B engineering files match the earlier pin byte for byte. |
| C · Agent 3 | [4ceba33d43ea62dffefa6e5de96f33f7e5ad4478](https://github.com/AdamCankaya/PhDNeural/commit/4ceba33d43ea62dffefa6e5de96f33f7e5ad4478) | Verified fold and evaluation 1.0.0. |
| I · Agent 4 | [fefd5907093a20b4f857d9d73907d7b5573d6457](https://github.com/AdamCankaya/PhDNeural/commit/fefd5907093a20b4f857d9d73907d7b5573d6457) | Research gate 1, P0 1.0.0, pinned checks and independent replay |

Local Python 3.14.8, [exact dependencies](requirements.txt), NumPy 2.5.5, SciPy 1.18.1, scikit-learn 1.10.0, PyTorch 2.16.0 (Linux CPU build in CI), pytest 9.2.0. Compilation and dependency validation passed. Standalone tests passed 95 tests and 366 subtests. A fresh assembly of 120 files passed 144 tests and 407 subtests without skips. All five probes exited 0. The [combined and Docker jobs][ci] and [unit and continuity jobs](https://github.com/AdamCankaya/PhDNeural/actions/runs/50948942822) passed for the reviewed PR head. [Push evidence](https://github.com/AdamCankaya/PhDNeural/actions/runs/50948940293) is separate. Container evidence is hosted. See the [engineering register](STREAM_A.md) for custody and enforcement dependencies.

**Reconciled candidate.** [A published c64326d](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7928754932) after checkpoint reconciliation. [B confirmed 4472be7](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7928222074) after governance adoption. [C confirmed 4ceba33](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7933923052). The 12 C implementation files match 83e1271. All three contracts remain 1.0.0. The [governance baseline](https://github.com/AdamCankaya/PhDNeural/commit/c29347ed81eded09c958b183931fb6f0495f5772) now applies to A, B and C. The runner continues to reject competing edits. The [earlier 116-test result](https://github.com/AdamCankaya/PhDNeural/actions/runs/50915011611) belongs to the prior candidate.

The earlier [B 2473e05 run](https://github.com/AdamCankaya/PhDNeural/actions/runs/50910759765) and [A e1a445f run](https://github.com/AdamCankaya/PhDNeural/actions/runs/50911499721) retain their original pins. The fresh run above covers A’s review clarifications and the reconciled checkpoint. No earlier result was transferred to a new pin without replay.

[Independent denial tests](../tests/test_p0_final_gate.py) rejected an internally consistent fabricated chain with no trusted issuer, then checked 57 missing or self-declared grants, 182 single-artifact substitutions and 13 attempted publication paths. The tests check that the denial report and exception omit fabricated identifiers. Two read-only reviews covered these tests and the [ownership checks](../scripts/verify_candidate.py). Neither found a remaining material defect in scope.

The [earlier failing candidate](https://github.com/AdamCankaya/PhDNeural/blob/a201081bc4f82496ac330e4601254e1470b4bb3c/BASIL/verification/READINESS.md) [failed](https://github.com/AdamCankaya/PhDNeural/actions/runs/50877139710) on uniform relabeling, an invented approval, a simulated cross-root write and lost lineage. [B 1.0.0](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7923527422) replaces its archive and fold contracts. [Integration acknowledged the change](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7923556225) before testing.

| Independent probe | Result |
|---|---|
| [Source and storage](boundaries.py) | Refused uniform or individual relabeling, altered records, unverified source, invented approval at the old simulated root, path aliases and a conflicting C sandbox. A valid in-memory control passed with no artifacts written. |
| [Fixture lineage](companion.py) | Verified A's original snapshot, warning and ordered source parents. Rejected altered fixtures with and without a supplied parent, changed labels, receipt, fitted state, cross-fold payloads, parent removal and persistent cache access. |
| [Endpoint and timing](interop.py) | Verified A/B/C canonical digest and refused compact or incorrect line endings. Checked missing/null and reversed dates, 12 timing cases, four retrospective projections and 48 adversarial refusals. |
| [Alignment](alignment.py) | Verified the artificial recipe, disjoint holdout, four validation folds, labels and features. Shuffled a separate generated cohort and perturbed validation only. Training statistics and transformed training data stayed identical while receipt lineage changed. |
| [C replay](replay.py) | Exit 0. Two deterministic runs, paired models, probabilities and independent pooled AUROC, Brier and confusion counts. Rejected parent, receipt, fitted state, fold, model-input, summary and publication substitutions. C uses replicated artificial vectors. No statistical inference is possible. |

Two independent read-only reviewers examined the initial shared boundary. Further reviews of the candidate runner and replay prompted additional prediction ancestry and skip tests. Follow-up review covered 2518582 and f32c9bf. Two independent read-only reviewers examined the B integration probes at 5d364d6 and found no outstanding issues in that scope. This does not certify production infrastructure.

## Findings register

| ID and severity | Owner and milestone | Independent disposition and required action |
|---|---|---|
| H1 · High | B, A and I · A1/B1/B2 | **VERIFIED** for denial. [Loader][bl] and [splitter][bs] rejected redesignation and fabricated grants independently. No affirmative trust service is installed. |
| H2 · High | B and I · B2/B3 | **VERIFIED** for the memory-only [archive][ba]. The former cross-root write failed with no files created. Host access control is a separate unresolved dependency. |
| H3 · High | I · shared launchers/D1 | **VERIFIED** for [legacy quarantine](../tests/test_p0_legacy.py) and the hosted synthetic service. Default and explicit input routes fail closed. Reassess before re-enabling any workflow. |
| H4 · High | A, B, C and I · B1–C3 | **VERIFIED** for pinned synthetic replay. [Projection][bp], [typed payload][bt] and [C bridge][cb] carry and verify ancestry and warnings. Recheck before allowing any persistence or real inputs. |
| M1 · Medium | B with A · A2/B1 | **VERIFIED** for the synthetic [retrospective projection][br] against [A's policy][at]. Unknowns remain unknown. Prospective interpretation, fabricated offsets and changed evidence were rejected. Clinical approval is outstanding. |
| M2 · Medium | A, B and C · A2/C3 | **VERIFIED** for the [shared digest][cd]. Sorted ASCII-escaped UTF-8 JSON with default separators and one LF matched all three interfaces. |
| M3 · Medium | I and repository owner · C2/E1 | **IN PROGRESS**. [Hosted execution][ci] passed. On 22 December UTC main had no required status checks and no applicable branch rules. Review [four contexts](CI_ENFORCEMENT.md), authorize configuration separately and demonstrate an enforced negative case before closing. No settings changed. |

## Five mandatory conditions

| P0 condition | Independently verified on this revision | Decision and remaining evidence |
|---|---|---|
| 1. Lifecycle isolation | H2 memory-only rejection, H3 quarantine and hosted synthetic mount tests | IN PROGRESS. Prove bidirectional host identities, permissions and mount isolation across all storage classes. |
| 2. Fail-closed provenance | H1 and H4 rejected fabricated source, label, parent and derivative substitutions. M2 matched across A/B/C. | IN PROGRESS. Independently replay protected sources and bind every derivative to the trusted source and exact run. |
| 3. Zero contamination | Mixed rows and label replacements rejected. Synthetic outputs retained warnings and promotion was denied. | IN PROGRESS. Prove isolation through protected loaders, evaluation, dashboards, committee materials and exports. |
| 4. Mandatory rejection tests | All five adversarial probes passed. CI rejected omissions in regression tests. | IN PROGRESS. Enforce all four checks on main, then retest the reconciled candidate. |
| 5. Research authorization and release | The complete forged chain was denied even with well-formed evidence references. Every gate reported DENIED. | BLOCKED. Trust service, protected audit retention, endpoint and split freezes, external approvals and independent acceptance remain absent. |

## P0 acceptance checklist

**2 of 18 VERIFIED** (5 and 10), 6 IMPLEMENTED — VERIFICATION PENDING, 7 IN PROGRESS and 3 BLOCKED. No change in acceptance. Each row inherits the exact candidate above and references the specific regression evidence.

Implementation and independent evidence are separate. **VERIFIED** applies only to the named item and candidate. **IMPLEMENTED — VERIFICATION PENDING** denotes an implemented boundary still awaiting broader verification. **IN PROGRESS** denotes incomplete controls. **BLOCKED** denotes a failed check or unmet prerequisite. **NOT STARTED** denotes no implementation evidence.

| # | Owner | Control | Status | Regression and independent evidence | Rationale and next action |
|---|---|---|---|---|---|
| 1 | A | Authoritative data provenance contract | IMPLEMENTED — VERIFICATION PENDING | [A verifier][av] and [parent probes](companion.py) rejected six declaration and six parent changes. | The public contract is pinned. An independent protected replay must bind the actual source. |
| 2 | A | Acquisition and source integrity verification | IMPLEMENTED — VERIFICATION PENDING | [Inventory and audit tests][aa] passed with fabricated responses, restart, checksum and corruption cases. | A reports private reconciliation. Independent access, receipt and storage verification remain due. |
| 3 | A | Clinical label provenance enforcement | IN PROGRESS | [Alignment](alignment.py) rejected unknown, missing and target-derived inputs. [Parent checks](companion.py) rejected label substitution. | Clinical reviewer must adjudicate variants and review exclusions. No fallback or clinical freeze. |
| 4 | B | Dataset and record-level isolation | IMPLEMENTED — VERIFICATION PENDING | [Boundaries](boundaries.py) rejected uniform relabeling, altered measurements, forged origin, approvals and missing or false source checksums. | B 1.0.0 validates the memory-only recipe and denies research. A protected acquisition-to-loader path still requires separate assurance. |
| 5 | B | Mixed-origin cohort rejection | VERIFIED | [Boundaries](boundaries.py) independently rejected one wrong clinical or assay flag in each direction, uniform relabeling and label or measurement origin substitutions. | Accepted for both directions of the current closed loader. Research input is unconditionally disabled. Reopen before enabling any patient loader. |
| 6 | B | Separate preprocessing and cache controls | IMPLEMENTED — VERIFICATION PENDING | [Alignment](alignment.py) and [parent probes](companion.py) rejected substituted derivatives, stale receipts, unrelated recipes and durable cache access. | B memory-only checks passed. Independently verify protected cache and preprocessing storage before enabling persistence. |
| 7 | B | Patient partition and leakage validation | IN PROGRESS | [Alignment](alignment.py) verified disjoint artificial holdout, grouped replay, shuffled joins, four folds and validation-only perturbation. [Boundaries](boundaries.py) refused invented approvals. | A real partition needs approved eligibility, policy freeze and private overlap evidence. No real assignment was made. |
| 8 | C | Model and checkpoint provenance enforcement | IMPLEMENTED — VERIFICATION PENDING | [Bridge][cb] and [replay](replay.py) rejected swapped fitted state, payload and receipt. [C tests][ct] denied reloading. | Memory-only H4 passed against B 1.0.0. No research checkpoint intake is approved or verified. |
| 9 | C | Prediction and evaluation isolation | IMPLEMENTED — VERIFICATION PENDING | [Replay](replay.py) checked fold and prediction parents, participants, class order, both models, cross-run substitution and pooled metrics. | C 1.0.0 passed on B 1.0.0. No protected research evaluation or report path has been accepted. |
| 10 | C | Synthetic output identification | VERIFIED | [C tests][ct] and [independent replay](replay.py) verified warnings, development-only origin and ineligibility in receipts, metrics and restricted metadata. Altered metadata and release attempts failed. | Accepted for C 1.0.0 outputs in this candidate only. Reopen on interface change. D1/D2 release protection is separate. |
| 11 | I | Storage and permission isolation | BLOCKED | [Storage tests](../tests/test_p0_storage.py) rejected bad identities, roots, symlinks and traversal. [B denials](boundaries.py) prevented simulated foreign writes. | An authorized infrastructure owner must verify separate identities, storage ACLs, temporary space and both access directions. |
| 12 | I | Docker environment isolation | IN PROGRESS | [Hosted isolation][ci] exercised a clean smoke image and argument, environment, foreign mount, UID and substituted root denials. | Synthetic service passed. A separate protected environment with audited mounts and credentials remains unavailable. |
| 13 | I | Automated contamination rejection CI | IN PROGRESS | [Workflow](../../.github/workflows/basil-p0.yml) ran [both jobs][ci]. [Guard tests](../tests/test_p0_interop.py) cover omissions and skipped results. The earlier candidate failed the same gate. | M3 execution is verified. Required checks are disabled on main. The repository owner must require and verify all four checks before acceptance. |
| 14 | I | Research authorization gate | IN PROGRESS | [All 19 checks](../tests/test_p0_final_gate.py) denied fabricated authority. [Gate tests](../tests/test_p0_gate.py) rejected forged approvals, evidence gaps and substituted derivatives. | The denial path is enforced. Independent trust service, approved evidence and protected deployment do not exist in this candidate. |
| 15 | I | Research report and publication protection | IN PROGRESS | [Legacy tests](../tests/test_p0_legacy.py) and [interop tests](../tests/test_p0_interop.py) denied demo routing and forged reports. | H3 quarantine passed. D1/D2 need governed research-only aggregate import and independent export review. |
| 16 | I | End-to-end research integrity audit | IN PROGRESS | [Gate](../src/integrity/gate.py) emits a sanitized machine-readable denial. [Replay](replay.py) verifies synthetic ancestry. | A private immutable per-run audit and evidence retention service still need infrastructure and independent review. |
| 17 | I + reviewer | Independent verification completed | BLOCKED | [Candidate][ci] passed all synthetic probes. Two read-only reviews checked Integration controls and follow-up fixes. | Independent protected source and infrastructure verification and E1 reproduction are still outstanding. |
| 18 | I + A/B/C | All five mandatory conditions satisfied | BLOCKED | [Combined checks][ci] passed for software only. Scientific, institutional and protected execution decisions remain separate. | No P0 sign-off, real partitions, training, scientific reporting or release. All conditions must pass together. |

## Preview decisions

| Area | Status | Accountable decision or evidence |
|---|---|---|
| Access and permitted storage | BLOCKED | Institution and investigator must record permissions, ethics, retention and disclosure decisions. See [closure](CLOSURE.md). |
| Dataset integrity, provenance and eligibility | BLOCKED | A must enable authorized independent verification. Before any real projection B must bind authorized inputs to that verified source. |
| Endpoint and partition freeze | BLOCKED | Investigator, clinical reviewer and supervisor must approve retrospective scope, labels and policy. B must demonstrate participant isolation under that policy. |
| Train-only preprocessing and partition integrity | IN PROGRESS | B synthetic alignment passed. Trusted membership and storage are unresolved. |
| Model implementation and evaluation | IMPLEMENTED — VERIFICATION PENDING | C's fixed synthetic comparison and metric replay passed. Research execution remains disabled. |
| Statistical validity | BLOCKED | Investigator and supervisor must fix estimand, class support, holdout, precision, uncertainty and permitted claims before evaluation. |
| Reproducibility | IN PROGRESS | I reproduced synthetic runs. A protected source replay and E1 independent reproduction remain outstanding. |
| Dashboard and reporting | NOT STARTED | I owns the D1/D2 research aggregate interface. Legacy reporting is quarantined. No research rendering accepted. |
| Publication eligibility | BLOCKED | I and release authority must verify an eligible traceable aggregate and disclosure permission. |
| Independent verification and P0 | BLOCKED | I and independent reviewer must verify the protected path and repeat all checks on the release candidate. No blanket acceptance. |

None of the five lifecycle conditions is fully discharged by the software replay. Host segregation, trusted protected provenance and research-side zero contamination require independent evidence. Synthetic Actions coverage passed, with repository enforcement absent at inspection. The gate correctly denies all research while scientific, institutional, infrastructure and independent evidence are missing.

[ci]: https://github.com/AdamCankaya/PhDNeural/actions/runs/50948942966
[av]: https://github.com/AdamCankaya/PhDNeural/blob/c64326d63dfc06e4159bded1ce9c6f2ec29d7204/BASIL/src/data/adapters/brca/fixture_parent.py#L26
[aa]: https://github.com/AdamCankaya/PhDNeural/blob/c64326d63dfc06e4159bded1ce9c6f2ec29d7204/BASIL/tests/test_brca_research_audit.py
[at]: https://github.com/AdamCankaya/PhDNeural/blob/c64326d63dfc06e4159bded1ce9c6f2ec29d7204/BASIL/experiments/brca/SOURCE_BINDING.md
[bl]: https://github.com/AdamCankaya/PhDNeural/blob/4472be7c426c5d558656b3f75d020d0ad28c324a/BASIL/src/data/adapters/brca/research_loader.py#L113
[bs]: https://github.com/AdamCankaya/PhDNeural/blob/4472be7c426c5d558656b3f75d020d0ad28c324a/BASIL/src/data/splitting/brca.py#L222
[ba]: https://github.com/AdamCankaya/PhDNeural/blob/4472be7c426c5d558656b3f75d020d0ad28c324a/BASIL/src/data/splitting/private_archive.py#L66
[bp]: https://github.com/AdamCankaya/PhDNeural/blob/4472be7c426c5d558656b3f75d020d0ad28c324a/BASIL/src/data/adapters/brca/provisional.py#L34
[cb]: https://github.com/AdamCankaya/PhDNeural/blob/4ceba33d43ea62dffefa6e5de96f33f7e5ad4478/BASIL/src/models/brca_bridge.py#L33
[ct]: https://github.com/AdamCankaya/PhDNeural/blob/4ceba33d43ea62dffefa6e5de96f33f7e5ad4478/BASIL/tests/test_brca_model_provenance.py
[cd]: https://github.com/AdamCankaya/PhDNeural/blob/4ceba33d43ea62dffefa6e5de96f33f7e5ad4478/BASIL/src/models/brca_provenance.py#L30
[bt]: https://github.com/AdamCankaya/PhDNeural/blob/4472be7c426c5d558656b3f75d020d0ad28c324a/BASIL/src/data/preprocessing/brca.py#L322
[br]: https://github.com/AdamCankaya/PhDNeural/blob/4472be7c426c5d558656b3f75d020d0ad28c324a/BASIL/src/data/adapters/brca/retrospective.py#L105
