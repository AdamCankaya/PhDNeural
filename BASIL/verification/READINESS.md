# BASIL research readiness - 2 January 2027

## A1 reporting dashboard · 8 January 2027

**ON HOLD - formal A1 acceptance.** Adam deferred sign-off on 2 January 2027 until qualified human experts independent of acquisition can participate. The original 8 January target remains historical. No replacement date or waiver. Keep [#492](https://github.com/AdamCankaya/PhDNeural/issues/492) and [#520](https://github.com/AdamCankaya/PhDNeural/issues/520) open. A2 endpoint design, literature review and synthetic checks are now the priority. No endpoint freeze, patient processing, research partitions, fitting, holdout access or release.

Use the [single R8 acceptance matrix](R8.md) for A1 and the source component of R11. Resume when Clara documents qualified independent coverage and the applicable authority and custodian confirm scope and access. Atlas identifies original evidence, Sentinel coordinates isolated reconciliation under the [review packet](A1_REVIEW_PACKET.md), Sage reassesses exceptions and Adam records the decision. Preserve originals now. Do not substitute a new digest or matching totals for independent evidence. See [Atlas](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8311764151), [Sage](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8311751266) and [Clara](https://github.com/AdamCankaya/PhDNeural/pull/587#issuecomment-8311841180).

| Completion state | Status | What remains |
|---|---|---|
| 1 · A1 ENGINEERING COMPLETE | COMPLETE | Main verification and handoff recorded in E08–E10. Reassess changed inputs. |
| 2 · A1 SCIENTIFIC AND GOVERNANCE ACCEPTANCE | BLOCKED | On hold pending independent human review, source reconciliation and applicable determinations. |
| 3 · RESEARCH EXECUTION AUTHORIZED | BLOCKED | All five P0 conditions, approved policies, people, environment, exact scope and independent assurance. |
| Separate export, publication and release | BLOCKED | New eligibility and disclosure review for each intended output. |

### Evidence and accountability

Snapshot **24 December 2026 UTC** for every row. Each ID inherits its state from E (1), G (2) or X (3). R is separate. Owner delivers evidence. Authority is accountable for the indicated decision, subject to documented competence and delegation. Adam retains investigator decisions. No agent confers human approval. “Complete” below applies only to the named scope. A pending item has no verified outcome. Reopen affected rows on changes to source, definition, software, evidence, reviewer, environment, authority or expiry. Keep signed material private.

All E evidence uses the [candidate and hosted checks](INTEGRATED_REPLAY.md), [A1 implementation matrix][a1patch] and exact revisions below. G uses that same inventory, the [scientific package](https://github.com/AdamCankaya/PhDNeural/blob/973f46aa0276a4b1bdcc11a89e98eb9b9f79ae61/BASIL/docs/scientific_review/SUPERVISOR_DECISION_PACKAGE.md), [institutional checklist](https://github.com/AdamCankaya/PhDNeural/blob/9aa79615fac5a21e0a1edcc88379a4e1fab69ccf/BASIL/docs/data/brca_institutional_review.md) and [interim record](A1_REVIEW_PACKET.md). X and R inherit the [mandatory amendment v1.0.0](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7904482795) and [18-item register](#p0-acceptance-checklist).

| ID and requirement | Owner / accountable authority | Status | Evidence · outstanding dependency → next action or reassessment |
|---|---|---|---|
| E01 Acquisition, release identity and metadata | 01 / PI | COMPLETE | Atlas snapshot, open-scope projection, ordered pages, count and duplicate checks for documented TCGA-BRCA release 46.0. Recheck on source or schema change. G04 covers actual inventory. |
| E02 Lineage and receipt origin | 01 + 04 / PI | COMPLETE | Corrected software 1.0.1, four offline and four restart denials without repair, both intact controls. Reopen on receipt, fingerprint or parent change. |
| E03 Integrity, restart and recovery | 01 / PI | COMPLETE | [Recovery tests][recoverypatch] cover fabricated missing/corrupted data, size, checksums, immutable evidence and restart. Recheck archive or recovery changes. No protected restore inferred. |
| E04 Reconciliation and sample selection logic | 01 / PI | COMPLETE | Inventory and acquisition tests cover distinct participant keys, specimen links, deterministic selection, repeated observations and exclusion accounting. Reassess on key, linkage or rule change. |
| E05 Separation and contamination controls | 02 + 03 + 04 / PI | COMPLETE | Fabricated inputs only. Six probes, paired controls, lineage denials and container isolation on the pinned candidate. Recheck changed mounts, tracks or fixtures. |
| E06 Combined tests and independent audits | 04 / independent technical reviewers | COMPLETE | [Recorded run](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8021033261), no outstanding High/Medium findings for that scope. Reopen on relevant diff. M3 enforcement remains separate. |
| E07 Exact-head adversarial review | PR owners + 04 / repository merge gate | COMPLETE | Six verdicts and checks in the dated snapshot below. Any push immediately invalidates the affected head’s eligibility until fresh results are verified. |
| E08 Documentation and handoff | 01 + 04 / PI | COMPLETE | [Atlas technical handoff](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8050741202). Original evidence remains under G04. |
| E09 Integration into main | 04 / Adam | COMPLETE | [#556](https://github.com/AdamCankaya/PhDNeural/pull/556), [#570](https://github.com/AdamCankaya/PhDNeural/pull/570) and [#523](https://github.com/AdamCankaya/PhDNeural/pull/523) landed in order. |
| E10 Verification of integrated main | 04 / independent technical reviewers | COMPLETE | Main e5a2b2e passed [tests](https://github.com/AdamCankaya/PhDNeural/actions/runs/51877290665), [P0](https://github.com/AdamCankaya/PhDNeural/actions/runs/51877290686) and [governance](https://github.com/AdamCankaya/PhDNeural/actions/runs/51877290669). Synthetic scope only. |
| G01 Scientific methodology and suitability | 05 / PI and qualified reviewer | PENDING EVIDENCE | See A1-05 below. Obtain qualified source reconciliation and reassess factual suitability and selection bias. Record material objections or accepted limits. |
| G02 Participant, specimen and clinical linkage | 01 + 05 / qualified reviewer | PENDING EVIDENCE | Reconcile repeats, missingness, exclusions, ambiguous chronology and linkage limitations. Distinguish documented selection from A2 freeze. |
| G03 Reviewer eligibility | 07 / competent appointing authority | PENDING EVIDENCE | Nomination recorded. Confirm qualifications, involvement and conflicts, independent-of-acquisition status and permitted scope. Use another qualified reviewer if incompatible. |
| G04 Independent original-source verification | 01 + 04 / qualified independent verifier | BLOCKED | After G03, G05–06 and explicit access, obtain signed versioned reconciliation of original evidence and recovery. Reported 1,098 decisions, 1,111 primary assay files and 401 provisional links are distinct units. Investigate differences without modifying the historical baseline. |
| G05 Use and ethics | 07 / applicable institution and access authority | PENDING EVIDENCE | Establish actual jurisdiction, permitted purpose, data tier, secondary-use terms and applicable determination or documented non-applicability. Record scope and expiry. |
| G06 Custody and disclosure | 07 + 01 / custodian | PENDING EVIDENCE | Document authorized reviewers, storage, encryption, recovery, access logs, retention, disposal and disclosure limits before handling originals. Recheck transfer or environment change. |
| G07 Investigator direction | 04 + 07 / Adam | COMPLETE | Interim nomination, limited approval and later committee reassessment recorded in packet A. Revisit on conflict, scope change or committee formation. |
| G08 Formal A1 decision | 04 + 05 + 07 / PI and applicable authorities | PENDING EVIDENCE | Resolve material G gaps, integrate E evidence, collect dated decisions and limitations. No automatic acceptance from merges or committee plans. |
| X01 Authorized operation | 07 / PI, institution and custodian | BLOCKED | Verify operation-specific authority, named people, environment, permitted access, dates, scope and independent evidence. A1 access never implies training rights. |
| X02 Endpoint, inputs and split | 01 + 02 + 05 / PI and qualified authorities | BLOCKED | Later gates require frozen endpoint, feature timing, approved partition policy, eligibility, training-only fits, leakage/overlap checks and sealed independent test. |
| X03 Five P0 conditions and exact-run authorization | 04 / independent reviewer, PI and custodian | BLOCKED | Require verified protected isolation and lineage, zero contamination, negative controls, private machine-readable audit and explicit scope approval for every run. Recheck before first benchmark. |
| R01 Publication, export and release | 04 + 07 / PI and applicable disclosure authority | BLOCKED | Independently validate each traceable research aggregate and clearance. Exclude demonstrations. No patient record or sensitive evidence export. |

### Historical review snapshot and integration order

The following December decisions and merge instructions are preserved for traceability. The dashboard above supersedes their statuses.

All six target main. After the [earlier snapshot 7c0466b85024526f84eb38ba2ebbc383ad1de287](https://github.com/AdamCankaya/PhDNeural/commit/7c0466b85024526f84eb38ba2ebbc383ad1de287), [main bb44a68](https://github.com/AdamCankaya/PhDNeural/commit/bb44a68dacbc9fa7b2ea0d8b6ff85b7886d822a1) added only the team operating model proposal. Rechecked all six against that revision. Git ancestry was checked independently of PR display metadata. Each simulated cleanly **in isolation**. No unresolved Gemini findings, no changes-requested verdicts, all applicable non-skipped head checks passed, zero formal GitHub reviews recorded. The active main ruleset requires GitHub Actions `review`, not all four proposed P0 contexts. See [enforcement](CI_ENFORCEMENT.md). Human approvals remain required. Obsolete request labels removed from #556 and #570 only. Rows describe the reviewed baseline before this report revision. Consult each live PR and the [#520 record](https://github.com/AdamCankaya/PhDNeural/issues/520) for successor heads. Never transfer verdicts between commits.

| PR | Reviewed head | Merge base with main | Gemini and successful required job | Order, dependency and action |
|---|---|---|---|---|
| [#558](https://github.com/AdamCankaya/PhDNeural/pull/558) · non-draft | [4da3664998ee28d3a6b4780a4a9220e288c1923d](https://github.com/AdamCankaya/PhDNeural/commit/4da3664998ee28d3a6b4780a4a9220e288c1923d) | 1ed142a128df182ca0daec5a51eeb42b797e0f13 | [APPROVE](https://github.com/AdamCankaya/PhDNeural/pull/558#issuecomment-8049943284) · [check](https://github.com/AdamCankaya/PhDNeural/actions/runs/51688299024/job/159780220741) | 07 continuity only. Obtain independent check. Does not complete the authority matrix. |
| [#564](https://github.com/AdamCankaya/PhDNeural/pull/564) · non-draft | [e4033642fea3e36f8ec7e0d0e9857a0e23ec8a7f](https://github.com/AdamCankaya/PhDNeural/commit/e4033642fea3e36f8ec7e0d0e9857a0e23ec8a7f) | 13b9dc3c31ba4c635976abb182bb73326e0e2390 | [APPROVE](https://github.com/AdamCankaya/PhDNeural/pull/564#issuecomment-8020557106) · [check](https://github.com/AdamCankaya/PhDNeural/actions/runs/51508885877/job/159185223541) | 04 continuity only. Recheck reporting update with #558. |
| [#555](https://github.com/AdamCankaya/PhDNeural/pull/555) · non-draft | [973f46aa0276a4b1bdcc11a89e98eb9b9f79ae61](https://github.com/AdamCankaya/PhDNeural/commit/973f46aa0276a4b1bdcc11a89e98eb9b9f79ae61) | 1ed142a128df182ca0daec5a51eeb42b797e0f13 | [APPROVE](https://github.com/AdamCankaya/PhDNeural/pull/555#issuecomment-8020592637) · [check](https://github.com/AdamCankaya/PhDNeural/actions/runs/51508955699/job/159185454128) | Obtain Sage’s updated scope and review before downstream #567. No milestone vote. |
| [#556](https://github.com/AdamCankaya/PhDNeural/pull/556) · draft | [9aa79615fac5a21e0a1edcc88379a4e1fab69ccf](https://github.com/AdamCankaya/PhDNeural/commit/9aa79615fac5a21e0a1edcc88379a4e1fab69ccf) | 1ed142a128df182ca0daec5a51eeb42b797e0f13 | [APPROVE](https://github.com/AdamCankaya/PhDNeural/pull/556#issuecomment-8020605461) · [check](https://github.com/AdamCankaya/PhDNeural/actions/runs/51508952944/job/159185445021) | Require Atlas final handoff and independent provenance review before landing. |
| [#570](https://github.com/AdamCankaya/PhDNeural/pull/570) · draft | [45733ec0a79fd0c9116429bd5f4ba286f30a656d](https://github.com/AdamCankaya/PhDNeural/commit/45733ec0a79fd0c9116429bd5f4ba286f30a656d) | 13b9dc3c31ba4c635976abb182bb73326e0e2390 | [APPROVE](https://github.com/AdamCankaya/PhDNeural/pull/570#issuecomment-8020974192) · [check](https://github.com/AdamCankaya/PhDNeural/actions/runs/51511294437/job/159193092257) | Independent B review and exact interface parity needed. Parallel to #556. |
| [#523](https://github.com/AdamCankaya/PhDNeural/pull/523) · draft | [548702d9ae6621ff1f87b627de47211b06585ef2](https://github.com/AdamCankaya/PhDNeural/commit/548702d9ae6621ff1f87b627de47211b06585ef2) | fbc09cf79fa6f9ffd9e3459f69f633a21451ec5a | [APPROVE](https://github.com/AdamCankaya/PhDNeural/pull/523#issuecomment-8020728310) · [check](https://github.com/AdamCankaya/PhDNeural/actions/runs/51509574629/job/159187499262) | Land controls after A and B parity, independent review and administrator decision on enforcement. Revalidate final main. |

[Ada’s compatibility response](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8049830198) was independently cross-checked. The Git blob IDs for endpoint.schema.json, provenance.json, synthetic.json, fixture_parent.py and endpoint.py matched across 9aa7961, 45733ec and 7c0466b. Preserve named policy and approved roster, no generic fallback. A software identity change never relabels original audit evidence.

The first two continuity records may proceed independently. #555 may proceed alongside the engineering sequence. Prioritize #556 and #570 before finalizing #523, with C already integrated. Preserve history and inspect the actual main tree after each landing. Require explicit approval for each listed merge and separately for draft promotion. No administrative bypass. Verify exact-head eligibility again at execution.

## A1 coordination · 24 December 2026 UTC

Sentinel owns this register. Only [#520](https://github.com/AdamCankaya/PhDNeural/issues/520) carries formal BRCA handoffs for the six permitted identifiers. Clara uses her governance PR. The requests below were read back from GitHub. No receipt by a session, new ACK, transfer, external approval or automatic activation follows from publication. Keep [#492](https://github.com/AdamCankaya/PhDNeural/issues/492) open. Recheck replies, changes and current-head review evidence on resumption.

| Owner and request | PR, branch and candidate at assignment | ACK and execution evidence | Dependency and exact next action |
|---|---|---|---|
| [A1-01 Atlas](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8020193369) | [#556](https://github.com/AdamCankaya/PhDNeural/pull/556) feat/brca-atlas-recovery `9aa79615fac5a21e0a1edcc88379a4e1fab69ccf` | [Updated scope](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8049692872) read back. ACK pending. [Prior handoff](https://github.com/AdamCankaya/PhDNeural/pull/556#issuecomment-7979165613) reports 226 + 182, compilation and two audits. | Return current tests, controls, eight refusals, hashes, review URL and private replay inventory. Separate original and corrected evidence. |
| A1-04 Sentinel | [#523](https://github.com/AdamCankaya/PhDNeural/pull/523) integration/brca-p0-controls `548702d9ae6621ff1f87b627de47211b06585ef2` | [Hosted evidence](INTEGRATED_REPLAY.md) confirmed. | Track owner evidence and confirm approved final main, without promoting any draft. |
| [A1-05 Sage](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8020194024) | [#555](https://github.com/AdamCankaya/PhDNeural/pull/555) review/brca-scientific-statistical `973f46aa0276a4b1bdcc11a89e98eb9b9f79ae61` | [Updated scope](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8049693548) read back. [ACK received](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8049753377). [Sage’s A1 determination](https://github.com/AdamCankaya/PhDNeural/blob/509281e482d664f2245e015f76d7ad55dba1120b/BASIL/docs/scientific_review/A1_INDEPENDENT_DETERMINATION.md) submitted on [#567](https://github.com/AdamCankaya/PhDNeural/pull/567), stacked on #555. Sage retains its Gemini requests. R8 identifies the independent source gap. | Reassess original provenance, participant reconciliation and A1 suitability after qualified verification. Distinguish reported counts from replay, A1 from A2 and later gates. |
| [A1-07 Clara](https://github.com/AdamCankaya/PhDNeural/pull/558#issuecomment-8020194778) | [#558](https://github.com/AdamCankaya/PhDNeural/pull/558) docs/continuity-agent-07 `4da3664998ee28d3a6b4780a4a9220e288c1923d` | [Updated scope](https://github.com/AdamCankaya/PhDNeural/pull/558#issuecomment-8049693940) read back. [Clara’s ACK and authority assessment](https://github.com/AdamCankaya/PhDNeural/pull/558#issuecomment-8049875883) received. Protected review blocked. | Validate actual separation, authority and custody privately. Keep #558 continuity-only. Complete [one packet](A1_REVIEW_PACKET.md) privately with the custodian. |

Sage conditionally accepts inventory and acquisition design, specimen rules and provisional exclusions. Synthetic engineering acceptance covers 548702d only. Historical source replay, factual reconciliation and scientific suitability remain blocked. Review #567 separately after #555 and recheck the target before integration. The specialist determination is evidence under review. It cannot grant acceptance or permission.

The [pre-correction register](https://github.com/AdamCankaya/PhDNeural/blob/5c68cb93884562edbfec418246432da726cb24e1/BASIL/verification/READINESS.md) preserves all prior statuses. Gemini issued exact-head APPROVE with no findings for [Atlas](https://github.com/AdamCankaya/PhDNeural/pull/556#issuecomment-8020416310), [Sage](https://github.com/AdamCankaya/PhDNeural/pull/555#issuecomment-8020410540) and [Clara](https://github.com/AdamCankaya/PhDNeural/pull/558#issuecomment-8020414403). Check each required PR-head job separately. [04 continuity](https://github.com/AdamCankaya/PhDNeural/commit/e4033642fea3e36f8ec7e0d0e9857a0e23ec8a7f) records the assignment.

### A1 decision record

| Requirement | Status | Evidence and remaining condition |
|---|---|---|
| Inventory implementation | PASSED | [Atlas implementation][a1patch] and synthetic audit tests. This is software scope only. |
| Receipt-origin correction | PASSED | [Corrected rehearsal](INTEGRATED_REPLAY.md) for 9aa7961 only. No protected replay. |
| Gemini review | PASSED | E07 at the exact baseline only. Recheck every updated head before any action. |
| Formal combined synthetic verification | PASSED | [Two successful hosted jobs](INTEGRATED_REPLAY.md) on 548702d and its PR rehearsal supersede the original failed pin. Verify actual main separately. |
| Independent source verification | BLOCKED | [Recovery controls][recoverypatch] require separate authority, a qualified independent verifier, private source and signed reconciliation. |
| Scientific A1 acceptance | PENDING EVIDENCE | Await Sage's current recommendation and resolution of R8. No A2 freeze is implied or needed for synthetic tests. |
| Temporary investigator approval | PASSED | [Direction recorded](A1_REVIEW_PACKET.md) within PI authority only. Interim designation does not demonstrate independence. |
| Institutional and data-use clearance | PENDING EVIDENCE | [Authority worksheet](A1_REVIEW_PACKET.md) requires documented determination, including any justified non-applicability. No inferred exemption. |
| Research execution | BLOCKED | [All five conditions](#p0-acceptance-checklist) remain necessary. No real-data work, partitions or unsealing. |
| Release | BLOCKED | No independent release-eligibility or disclosure decision. Synthetic results are excluded. |

[a1patch]: https://github.com/AdamCankaya/PhDNeural/blob/9aa79615fac5a21e0a1edcc88379a4e1fab69ccf/BASIL/docs/data/brca_A1_acceptance.md
[recoverypatch]: https://github.com/AdamCankaya/PhDNeural/blob/9aa79615fac5a21e0a1edcc88379a4e1fab69ccf/BASIL/docs/data/brca_recovery.md

## Engineering record

Current technical evidence is in the [independent retest](INTEGRATED_REPLAY.md). The older failure below is retained for traceability. Direct row count below: 2 scoped synthetic passes (5 and 10), 7 pending evidence and 9 blocked. The earlier summary count of 6 pending and 10 blocked was a counting error, not a status change. All protected operations remain denied.

**Research training, real-patient partitions and release are BLOCKED.** The 30 April 2027 research preview is at risk. The date is unchanged. [A1/A2 assessment and decisions](CLOSURE.md) · [Reproduction guide](README.md) · [#520 amendment](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7904482795) · [#492](https://github.com/AdamCankaya/PhDNeural/issues/492)

**SYNTHETIC · DEVELOPMENT ONLY · INELIGIBLE FOR SCIENTIFIC EVIDENCE** applies to all verification here. No private data or evidence was accessed. Two items are verified within the current development-only boundary. Both must be rechecked if that boundary changes.

## Engineering milestones · April preview

All dates are 2027 targets from the [preview plan](../docs/plans/RESEARCH_PREVIEW_2027-04-30.md). Source pins below apply to the [combined candidate](https://github.com/AdamCankaya/PhDNeural/commit/0d970f730af444fc989c148631152beefc3237f3). No formal milestone has been accepted here. All patient operations, independent test access, training, evaluation and release remain blocked. Sage’s [A review](https://github.com/AdamCankaya/PhDNeural/pull/555) and [B/C review](https://github.com/AdamCankaya/PhDNeural/pull/567) are advisory. Clara coordinates human decision evidence. Adam and qualified authorities decide.

| Target | Owner and source | Implementation and independent synthetic evidence | Open decision and exact next action |
|---|---|---|---|
| A1 · 8 Jan | Atlas · 9aa7961 | Engineering complete through e5a2b2e. | Formal acceptance on hold pending independent human review. |
| A2 · 22 Jan | Atlas · 9aa7961 | Digest and retrospective timing checks passed. Endpoint provisional. | Investigator and qualified clinical reviewer must settle index, outcome, timing and eligibility before freeze. |
| B1 · 5 Feb | Ada · 45733ec | Fabricated loader ordering, exclusions and lineage passed. | Resolve A1 trust, verify source and timestamp policy, then recheck corrected A with B. |
| B2 · 12 Feb | Ada · 45733ec | Deterministic grouped folds and synthetic reserve denials passed. | Approve population and split policy. Provide independent roster custody and enforced holdout denials. No reservation. |
| B3 · 19 Feb | Ada · 45733ec | Training-only fit, ordering and parent checks passed. | Verify protected identity separation and per-fold artifacts on an authorized protocol. |
| C1 · 26 Feb | Max · f4e1d56 | Two provisional baselines, configuration and RNG checks passed. | Adam chooses baselines after Sage’s review. Max must preserve initialization and signed input lineage. |
| C2 · 5 Mar | Max · f4e1d56 | Paired synthetic runs and deterministic completion receipts passed. | Check common omissions against an independent roster, mixed attempts, reserve crossings and durable failure evidence. |
| C3 · 12 Mar | Max · f4e1d56 | Pair alignment, binary class order and report parent checks passed. | Sage reviews within-fit versus pooled interpretation, uncertainty and decision rules. Investigator approves estimand before research use. |

## Candidate and independent evidence

Every row below uses the [integrated run and scope](INTEGRATED_REPLAY.md). Do not carry a historical green result across a changed pin. I denotes Agent 4. Peer code is assembled in a temporary directory from Git objects and excluded from the [integration PR](https://github.com/AdamCankaya/PhDNeural/pull/523).

| Owner | Reviewed commit | Interface |
|---|---|---|
| A · Agent 1 · #556 · receipt check 1.0.1 | [9aa79615fac5a21e0a1edcc88379a4e1fab69ccf](https://github.com/AdamCankaya/PhDNeural/commit/9aa79615fac5a21e0a1edcc88379a4e1fab69ccf) | Endpoint, provenance and fixture parent 1.0.0, provisional |
| B · Agent 2 · #570 | [45733ec0a79fd0c9116429bd5f4ba286f30a656d](https://github.com/AdamCankaya/PhDNeural/commit/45733ec0a79fd0c9116429bd5f4ba286f30a656d) | verified_fold 1.0.0, synthetic overlay on the landed #522 implementation |
| C · Agent 3 · #561 extension 1.1.0 | [f4e1d569a6756f944e326c7b441f17be4c56b50b](https://github.com/AdamCankaya/PhDNeural/commit/f4e1d569a6756f944e326c7b441f17be4c56b50b) | Verified fold and evaluation 1.0.0. |
| I · Agent 4 | [548702d9ae6621ff1f87b627de47211b06585ef2](https://github.com/AdamCankaya/PhDNeural/commit/548702d9ae6621ff1f87b627de47211b06585ef2) | basil-integration/2 · synthetic candidate |

**Earlier runs only.** Local Python 3.14.8, [exact dependencies](requirements.txt), NumPy 2.5.5, SciPy 1.18.1, scikit-learn 1.10.0, PyTorch 2.16.0 (Linux CPU build in CI), pytest 9.2.0. Compilation and dependency validation passed. The [checkpoint replay](A_CHECKPOINT_REVIEW.md) passed 106 tests and 366 subtests standalone, 155 tests and 407 subtests combined, zero skips and five probes. The previous A c64326d and Integration fefd590 baseline passed 95 and 144 tests respectively in standalone and combined runs. Its [combined and Docker jobs][ci] and [unit and continuity jobs](https://github.com/AdamCankaya/PhDNeural/actions/runs/50948942822) are historical.

**Prior checkpoint.** [A published 9cce3e6](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7936953887) after checkpoint reconciliation. [B confirmed 4472be7](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7928222074) after governance adoption. [C confirmed 4ceba33](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7933923052). The 12 C implementation files match 83e1271. All three contracts remain 1.0.0. The [governance baseline](https://github.com/AdamCankaya/PhDNeural/commit/c29347ed81eded09c958b183931fb6f0495f5772) applies to B and C. A inherits 1883acf with both parents pinned. The runner continues to reject competing edits. The [earlier 116-test result](https://github.com/AdamCankaya/PhDNeural/actions/runs/50915011611) belongs to the prior candidate.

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

[Atlas receipt defect](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7946505603) · **HIGH · corrected locally, formal closure BLOCKED**. Eight altered origins failed the independent refusal criterion at the assay cache boundary. H1 denotes the loader and gate denials only. Parent and copy checks do not replace first-use validation. Atlas must publish the correction and 04 must independently rerun [the mandatory challenge](receipt_origin.py) against its exact revision. No protected replay or observed cohort contamination is asserted.

| ID and severity | Owner and milestone | Independent disposition and required action |
|---|---|---|
| H1 · High | B, A and I · A1/B1/B2 | **VERIFIED** for synthetic denial only. [Corrected hosted checks](INTEGRATED_REPLAY.md) refused 8/8 with no rewrite. [Loader][bl] and [splitter][bs] rejected redesignation and fabricated grants. Protected positive trust still blocked. |
| H2 · High | B and I · B2/B3 | **VERIFIED** for the memory-only [archive][ba]. The former cross-root write failed with no files created. Host access control is a separate unresolved dependency. |
| H3 · High | I · shared launchers/D1 | **VERIFIED** for [legacy quarantine](../tests/test_p0_legacy.py) and the hosted synthetic service. Default and explicit input routes fail closed. Reassess before re-enabling any workflow. |
| H4 · High | A, B, C and I · B1–C3 | **VERIFIED** for pinned synthetic replay. [Projection][bp], [typed payload][bt] and [C bridge][cb] carry and verify ancestry and warnings. Recheck before allowing any persistence or real inputs. |
| M1 · Medium | B with A · A2/B1 | **VERIFIED** for the synthetic [retrospective projection][br] against [A's policy][at]. Unknowns remain unknown. Prospective interpretation, fabricated offsets and changed evidence were rejected. Clinical approval is outstanding. |
| M2 · Medium | A, B and C · A2/C3 | **VERIFIED** for the [shared digest][cd]. Sorted ASCII-escaped UTF-8 JSON with default separators and one LF matched all three interfaces. |
| M3 · Medium | I and repository owner · C2/E1 | **BLOCKED**. [Hosted tests](INTEGRATED_REPLAY.md) passed. The active review rule does not enforce the four P0 contexts. [Proposal](CI_ENFORCEMENT.md) awaits explicit administrative authority and independent proof. |

## Five mandatory conditions
All five remain open for research. Scope below follows the [full approved amendment](https://github.com/AdamCankaya/PhDNeural/issues/520) and [effective notice](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-7904482795). E = engineering, G = A1 acceptance and X = execution. [Local and hosted environments](INTEGRATED_REPLAY.md) used independently fabricated fixtures only. No protected environment or human clearance verified.
| P0 condition and owner | Implemented and independently demonstrated on the synthetic candidate | Protected verification, acceptance and authorization still required |
|---|---|---|
| 1 · Isolation · 04 + custodian | E05 synthetic mount and cross-use denials passed. | BLOCKED G06/X01. Custodian and independent verifier must prove separate identities, permissions and storage both ways for originals through caches, models, figures and exports. Only reviewed code may cross. Public patient data remain patient-derived. |
| 2 · Provenance · 01–04 | E02–05 origin and parent checks rejected substitutions and missing or conflicting evidence. | BLOCKED G04/X03. Independently verify trusted original receipts, checksums, source, membership, versions, every derivative and revalidation on load, reuse and export. No flag or caller digest suffices. |
| 3 · Zero contamination · 01–04 | E05 hostile mixed origins, fallback, fabricated labels and artifact promotion denied. | BLOCKED X03/R01. Require custodian evidence of zero synthetic records, transforms, checkpoints, caches, predictions, substituted outcomes or demo results in research. Independently verify quarantine, warnings, dashboard and publication exclusion. |
| 4 · Mandatory CI · 04 + administrator | E05–06 six probes, eight origin refusals and positive controls passed without skips. No patient data permitted in CI. | BLOCKED X03. Independently verify required rejection coverage and enforcement on final main. M3 needs authorized branch configuration and blocking proof. No protected data test is required to recognize a synthetic pass. |
| 5 · Authorization and release · PI + qualified authorities | E05 forged approvals denied. Gate stays closed. | BLOCKED X01–03/R01. Require every exact-run condition, personnel and lawful purpose, independent end-to-end evidence, sealed holdout, explicit approval and private machine-readable audit. Recheck before any separate aggregate release. |

## P0 acceptance checklist

**2 of 18 VERIFIED** (5 and 10), 5 IMPLEMENTED — VERIFICATION PENDING, 7 IN PROGRESS and 4 BLOCKED. Item 2 was reopened after a fabricated negative case failed. Each row inherits the exact candidate above and references the specific regression evidence.

Implementation and independent evidence are separate. **VERIFIED** applies only to the named item and candidate. **IMPLEMENTED — VERIFICATION PENDING** denotes an implemented boundary still awaiting broader verification. **IN PROGRESS** denotes incomplete controls. **BLOCKED** denotes a failed check or unmet prerequisite. **NOT STARTED** denotes no implementation evidence.

| # | Owner | Control | Status | Regression and independent evidence | Rationale and next action |
|---|---|---|---|---|---|
| 1 | A | Authoritative data provenance contract | PENDING EVIDENCE | [A verifier][av] and [parent probes](companion.py) rejected six declaration and six parent changes. | The public contract is pinned. An independent protected replay must bind the actual source. |
| 2 | A | Acquisition and source integrity verification | BLOCKED | [Atlas tests][a1patch] and [independent trial](INTEGRATED_REPLAY.md) passed on fabricated inputs including 8/8 refusals after the old pin failed. | Hosted pin verified. Authenticate acquisition, full lineage and backup under authorized independent custody. |
| 3 | A | Clinical label provenance enforcement | PENDING EVIDENCE | [Alignment](alignment.py) rejected unknown, missing and target-derived inputs. [Parent checks](companion.py) rejected label substitution. | Clinical reviewer must adjudicate variants and review exclusions. No fallback or clinical freeze. |
| 4 | B | Dataset and record-level isolation | PENDING EVIDENCE | [Boundaries](boundaries.py) rejected uniform relabeling, altered measurements, forged origin, approvals and missing or false source checksums. | B 1.0.0 validates the memory-only recipe and denies research. A protected acquisition-to-loader path still requires separate assurance. |
| 5 | B | Mixed-origin cohort rejection | PASSED | [Boundaries](boundaries.py) independently rejected one wrong clinical or assay flag in each direction, uniform relabeling and label or measurement origin substitutions. | Accepted for both directions of the current closed loader. Research input is unconditionally disabled. Reopen before enabling any patient loader. |
| 6 | B | Separate preprocessing and cache controls | PENDING EVIDENCE | [Alignment](alignment.py) and [parent probes](companion.py) rejected substituted derivatives, stale receipts, unrelated recipes and durable cache access. | B memory-only checks passed. Independently verify protected cache and preprocessing storage before enabling persistence. |
| 7 | B | Patient partition and leakage validation | BLOCKED | [Alignment](alignment.py) verified disjoint artificial holdout, grouped replay, shuffled joins, four folds and validation-only perturbation. [Boundaries](boundaries.py) refused invented approvals. | A real partition needs approved eligibility, policy freeze and private overlap evidence. No real assignment was made. |
| 8 | C | Model and checkpoint provenance enforcement | PENDING EVIDENCE | [Bridge][cb] and [replay](replay.py) rejected swapped fitted state, payload and receipt. [C tests][ct] denied reloading. | Memory-only H4 passed against B 1.0.0. No research checkpoint intake is approved or verified. |
| 9 | C | Prediction and evaluation isolation | PENDING EVIDENCE | [Replay](replay.py) checked fold and prediction parents, participants, class order, both models, cross-run substitution and pooled metrics. | C 1.0.0 passed on B 1.0.0. No protected research evaluation or report path has been accepted. |
| 10 | C | Synthetic output identification | PASSED | [C tests][ct] and [independent replay](replay.py) verified warnings, development-only origin and ineligibility in receipts, metrics and restricted metadata. Altered metadata and release attempts failed. | Accepted for C 1.0.0 outputs in this candidate only. Reopen on interface change. D1/D2 release protection is separate. |
| 11 | I | Storage and permission isolation | BLOCKED | [Storage tests](../tests/test_p0_storage.py) rejected bad identities, roots, symlinks and traversal. [B denials](boundaries.py) prevented simulated foreign writes. | An authorized infrastructure owner must verify separate identities, storage ACLs, temporary space and both access directions. |
| 12 | I | Docker environment isolation | PENDING EVIDENCE | [Hosted isolation][docker] exercised a clean smoke image and argument, environment, foreign mount, UID and substituted root denials. | Synthetic service passed. A separate protected environment with audited mounts and credentials remains unavailable. |
| 13 | I | Automated contamination rejection CI | BLOCKED | [Mandatory workflow](../../.github/workflows/basil-p0.yml) caught the earlier failure. [Corrected hosted run](INTEGRATED_REPLAY.md) passed. | Enforcement still missing. Require mandatory contexts and independent failure-blocking evidence. |
| 14 | I | Research authorization gate | BLOCKED | [All 19 checks](../tests/test_p0_final_gate.py) denied fabricated authority. [Gate tests](../tests/test_p0_gate.py) rejected forged approvals, evidence gaps and substituted derivatives. | The denial path is enforced. Independent trust service, approved evidence and protected deployment do not exist in this candidate. |
| 15 | I | Research report and publication protection | BLOCKED | [Legacy tests](../tests/test_p0_legacy.py) and [interop tests](../tests/test_p0_interop.py) denied demo routing and forged reports. | H3 quarantine passed. D1/D2 need governed research-only aggregate import and independent export review. |
| 16 | I | End-to-end research integrity audit | BLOCKED | [Gate](../src/integrity/gate.py) emits a sanitized machine-readable denial. [Replay](replay.py) verifies synthetic ancestry. | A private immutable per-run audit and evidence retention service still need infrastructure and independent review. |
| 17 | I + reviewer | Independent verification completed | BLOCKED | [Trial](INTEGRATED_REPLAY.md) passed six probes and two read-only technical audits. Historical failure retained. | Independent protected source and infrastructure verification and E1 reproduction are still outstanding. |
| 18 | I + A/B/C | All five mandatory conditions satisfied | BLOCKED | All five conditions assessed above. No collective acceptance. | No P0 sign-off, real partitions, training, scientific reporting or release. All conditions must pass together. |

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
[av]: https://github.com/AdamCankaya/PhDNeural/blob/9aa79615fac5a21e0a1edcc88379a4e1fab69ccf/BASIL/src/data/adapters/brca/fixture_parent.py#L26
[aa]: https://github.com/AdamCankaya/PhDNeural/blob/9aa79615fac5a21e0a1edcc88379a4e1fab69ccf/BASIL/tests/test_brca_research_audit.py
[at]: https://github.com/AdamCankaya/PhDNeural/blob/9aa79615fac5a21e0a1edcc88379a4e1fab69ccf/BASIL/experiments/brca/SOURCE_BINDING.md
[bl]: https://github.com/AdamCankaya/PhDNeural/blob/45733ec0a79fd0c9116429bd5f4ba286f30a656d/BASIL/src/data/adapters/brca/research_loader.py#L113
[bs]: https://github.com/AdamCankaya/PhDNeural/blob/45733ec0a79fd0c9116429bd5f4ba286f30a656d/BASIL/src/data/splitting/brca.py#L222
[ba]: https://github.com/AdamCankaya/PhDNeural/blob/45733ec0a79fd0c9116429bd5f4ba286f30a656d/BASIL/src/data/splitting/private_archive.py#L66
[bp]: https://github.com/AdamCankaya/PhDNeural/blob/45733ec0a79fd0c9116429bd5f4ba286f30a656d/BASIL/src/data/adapters/brca/provisional.py#L34
[cb]: https://github.com/AdamCankaya/PhDNeural/blob/f4e1d569a6756f944e326c7b441f17be4c56b50b/BASIL/src/models/brca_bridge.py#L33
[ct]: https://github.com/AdamCankaya/PhDNeural/blob/f4e1d569a6756f944e326c7b441f17be4c56b50b/BASIL/tests/test_brca_model_provenance.py
[cd]: https://github.com/AdamCankaya/PhDNeural/blob/f4e1d569a6756f944e326c7b441f17be4c56b50b/BASIL/src/models/brca_provenance.py#L30
[bt]: https://github.com/AdamCankaya/PhDNeural/blob/45733ec0a79fd0c9116429bd5f4ba286f30a656d/BASIL/src/data/preprocessing/brca.py#L322
[br]: https://github.com/AdamCankaya/PhDNeural/blob/45733ec0a79fd0c9116429bd5f4ba286f30a656d/BASIL/src/data/adapters/brca/retrospective.py#L105

[docker]: https://github.com/AdamCankaya/PhDNeural/actions/runs/51033966870/job/157564878583
