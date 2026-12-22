# Agent 4 A1/A2 engineering closure assessment

The [January milestones](../docs/plans/RESEARCH_PREVIEW_2027-04-30.md) are assessed against [A's published acceptance report](https://github.com/AdamCankaya/PhDNeural/blob/c64326d63dfc06e4159bded1ce9c6f2ec29d7204/BASIL/docs/data/brca_A1_acceptance.md) and [Agent 4's independent synthetic checks](READINESS.md). Private acquisition results below are A-reported. Independent protected replay and permitted-use decisions are outstanding.

## Reconciled synthetic review · 22 December 2026 UTC

**A1 engineering package ready for independent protected review. A2 remains provisional.** The [exact candidate and 18 decisions](READINESS.md) use A 9cce3e6, B 4472be7, C 4ceba33 and Integration f9d905b. The [new replay](A_CHECKPOINT_REVIEW.md) passed 155 tests, 407 subtests and five probes without skips. The previous c64326d / fefd590 [hosted run](https://github.com/AdamCankaya/PhDNeural/actions/runs/50948942966) and local replay passed 144 tests and 407 subtests with no skips. These are synthetic software checks. No protected acquisition, real partition, research training or scientific release was performed.

H1–H4 and M1–M2 passed the specific synthetic or denial checks. M3 remains open. All four [CI contexts](CI_ENFORCEMENT.md) passed on the parent #523 branch. Main has no required checks or applicable branch rules at inspection. Recheck the final ordered candidate and verify repository enforcement. [Stream A](STREAM_A.md) tracks the separate governance, recovery and independent review requirements. The gate must stay closed until independent source review, host isolation, trusted evidence, retained audits and research-only reporting controls are established.

Only mixed-origin cohort rejection and permanent identification of synthetic outputs have engineering acceptance. All five P0 conditions remain open as end-to-end requirements. The 252 additional denial subtests cover fabricated authorization and derivative evidence only. They cannot qualify a real source, endpoint, model or report.

## A1 · Acquisition and source

| Original requirement | Assessment |
|---|---|
| Pin dataset identity, scope and version | A reports TCGA-BRCA release 46.0, source projection and dictionary checks, two agreeing paginated searches and rejection tests. Engineering implemented. Independent source replay remains. |
| Verify open-only access and acquisition boundaries | A reports open public search and released STAR-Counts checks with no controlled retrieval. This establishes technical acquisition scope only. Investigator and institutional permitted-use confirmation remain open. |
| Establish complete cohort identity and deterministic joins | A reports pagination reconciliation, unique case/person checks and deterministic case-to-sample-to-assay lineage. Replay and downstream independent compatibility remain pending. |
| Preserve source bytes and verify integrity | A reports resumable immutable archive, GDC MD5 and local SHA-256 checks, assay bounds, dictionary and finite/nonnegative TPM validation. Restore and access separation need infrastructure-owner verification. |
| Establish clinical label source and exclusions | A reports index-diagnosis mapping, source-code retention and exclusion handling. Qualified pathology review is still required for N0 variants, N1mi, treatment and missing-time cases. |
| Maintain data-use evidence and prevent unauthorized access | A reports technical open-access checks. Institutional permission, storage, ethics, disclosure and retention determinations are not evidenced as approved. |
| Publish usable handoff and independent acceptance | A reports source-binding and handoff artifacts. Agent 4 must independently verify interfaces and P0 controls before engineering acceptance. |

**8 January A1 disposition** — Inventory and access register, private manifest design, open-only filtering, pagination, restart, missing-file and checksum refusal and distinct-participant reconciliation are present in A's submission. The combined synthetic inventory and research-audit suites passed. The protected snapshot and acquisition receipts were outside this audit. Keep independent source acceptance pending. Public availability and de-identification confer no training permission.

## A2 · Endpoint and analysis

| Original requirement | Assessment |
|---|---|
| Define endpoint and preserve exact labels | A proposes AJCC 7 pN0 versus pN1–3 under endpoint 1.0.0 with original codes and edition. It is provisional. Obtain investigator and qualified clinical review, then formally approve and freeze identity before research use. |
| Define baseline eligibility and timing | Proposed retrospective projection distinguishes procurement, receipt and treatment offsets, preserves unknown values and rejects impossible order. A reports boundary fixtures. B 1.0.0 independently passed synthetic retrospective replay, including preserved unknowns and 48 denials. No timestamp may be invented. |
| Define patient-level partition policy | A proposes a sealed holdout and development folds but reports no actual assignments. Approve and freeze eligibility and split policy, then independently check uniqueness, overlap, grouping and leakage. No partitions are authorized by this assessment. |
| Freeze statistical analysis and evaluation | A provides an analysis plan and provisional thresholds/uncertainty design. Investigator and supervisor must resolve cohort scope, holdout and precision. Qualified review must resolve endpoint variants. Scientific approval remains pending. |
| Ensure training-only transformations and baseline validity | This depends on B's receipt, split and preprocessing contracts and C's model/evaluation contract. Fabricated checks passed for train-only scaling and comparison. Research verification remains outstanding. Future follow-up must not enter baseline predictors. |

**22 January A2 disposition** — The [scientific review](https://github.com/AdamCankaya/PhDNeural/blob/c64326d63dfc06e4159bded1ce9c6f2ec29d7204/BASIL/experiments/brca/A2_SCIENTIFIC_REVIEW.md), endpoint card and schema, reported exclusion flow, expression feature allowlist, precision worksheet, label examples and [analysis proposal](https://github.com/AdamCankaya/PhDNeural/blob/c64326d63dfc06e4159bded1ce9c6f2ec29d7204/BASIL/experiments/brca/STATISTICAL_ANALYSIS_PLAN.md) support a conditional feasibility review only. Independent tests cover fabricated label mapping and outcome refusal. Neither endpoint nor partition policy is ready for formal freeze. Endpoint validity, treatment timing, unknown handling, cohort feasibility and statistical design require named human decisions and evidence. The synthetic timing checks confer no clinical approval.

The current analysis proposal calls for pooled out-of-fold AUROC per seed. Scores from different fold fits may not be comparable. Before fitting, the investigator and statistical reviewer should decide whether to add the proposed within-fold sensitivity analysis weighted by positive–negative pairs. Document unsupported folds, direction changes and uncertainty limits. A within-fold diagnostic cannot establish performance of one refitted model or replace sealed evaluation.

## Research and institutional decisions

[Agent 05 registered for independent scientific and statistical review](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7928374049). This is a review assignment. Its results, clinical adjudication and formal approval remain separate.

- The **investigator and supervisor** must approve research question, endpoint scope, comparator, cohort, holdout and precision/uncertainty targets.
- A **qualified clinical or pathology reviewer** must adjudicate N0 variants, N1mi, treatment interpretation and missing/ambiguous timing and document endpoint inclusion rules.
- The **institution** must [confirm](https://github.com/AdamCankaya/PhDNeural/blob/c64326d63dfc06e4159bded1ce9c6f2ec29d7204/BASIL/docs/data/brca_institutional_review.md) applicable data-use, ethics, storage, access, retention and disclosure conditions. No institutional authorization is claimed here.
- **Integration** must independently verify source and parent lineage, bidirectional isolation, participant partitions, train-only transforms, compatible contracts, contamination refusals, reporting eligibility and mandatory CI on exact candidate commits.
- The **research release authority** must separately verify every prerequisite and recorded evidence. Engineering completion does not supply scientific or institutional approval.

## P0 and preview critical path

**The 30 April 2027 research preview is at risk. Its date is unchanged.** The proposed retrospective characterization of recorded nodal category narrows the original overall-stage question. It does not establish prospective prediction or clinical utility. Document the scope decision for #492, the dissertation and Paper 1. Exclude target components, treatment and future follow-up as predictors. Synthetic performance cannot support model superiority or dissertation claims. Defer search expansion until a defensible baseline exists.

January decisions feed B1–B3 by 19 February, C1–C3 by 12 March, D1–D2 by 26 March, E1 independent replay by 2 April, E2–E4 documentation, rehearsal and freeze by 23 April and E5 delivery on 30 April. The plan permits a software demonstration while requiring the research preview to remain incomplete if access, endpoint validity, class support, reproducibility or privacy checks fail. Synthetic results cannot count as research evidence.

1. The current A/B/C 1.0.0 synthetic candidate passed source-denial, storage, parent, timing, digest and C replay checks. Recheck the protected boundary before considering actual research inputs. Obtain explicit peer ACKs before relying on breaking contract changes.
2. Independently assemble a fresh candidate from pinned compatible A/B/C commits. Retest H1–H4, M1/M2, prediction/report eligibility, invalid cases and deterministic synthetic replay. Do not weaken tests to accommodate a failing candidate.
3. Combined CI and Docker negatives passed. Confirm mandatory repository enforcement and require a fresh green run after every candidate change. Complete independent review and infrastructure-level permission verification where available.
4. Obtain endpoint, eligibility, statistical, clinical and institutional decisions and their records. Only then consider freeze, partitions or research authorization through their distinct gates.
5. If any prerequisite is unresolved by preview, report the blocker with evidence and present only explicitly labelled synthetic software capabilities. Do not present demo metrics as findings.

## Decision

**Research training and release are denied.** [The register](READINESS.md) distinguishes verified engineering behavior from outstanding controls for all five P0 conditions. A1 artifacts and A2 feasibility work may continue through review. No overall P0 acceptance, actual partitions, endpoint freeze or release is implied.
