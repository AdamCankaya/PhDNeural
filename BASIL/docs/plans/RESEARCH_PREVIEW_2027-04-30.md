# BASIL v0.1 Research Preview · 30 April 2027

> [Seven permanent roles](../agents/INVESTIGATOR_GUIDE.md) · [Operational workstreams](../agents/WORKSTREAMS.md). Agent 04 coordinates engineering and 07 coordinates approval evidence. STREAM-A-01 and STREAM-B-01 are operational priorities, separate from research milestones A1–E5. Only applicable human authorities can approve research.

**Delivery window** · 21 December 2026 – 30 April 2027

**Audience** · Dissertation supervisor and research team

**Status** · Execution plan. The endpoint, assay, cohort size and model scores are pending the open-data audit.

[Spring objectives](../../phd_basil_master_plan.md) · [Roadmap](ROADMAP.md) · [Research integrity](RESEARCH_INTEGRITY.md) · [Paper 1 draft](../../papers/PAPER_1_BRCA.md)

On 30 April, a supervisor should be able to follow the path from an eligible breast cancer cohort to two predictions for every validation participant, compare the models on screen and take away a figure and a table that match the run. A second Codex agent must be able to reproduce that comparison from a clean environment. All displayed results are exploratory, development-only research.

## Six acceptance criteria

| ID | Recommendation | What the agent must demonstrate | Evidence to retain |
|---|---|---|---|
| R1 | A working breast cancer prediction pipeline | Run one audited TCGA-BRCA endpoint from acquisition through preprocessing, training and held-out fold predictions. Show why each input was available at the prediction time. | Endpoint card, cohort flow, feature allowlist, private split manifest and passing label and leakage tests |
| R2 | A reproducible training and evaluation process | Rebuild elastic net and a fixed multilayer perceptron (MLP) on identical patient folds from a pinned environment. A second agent verifies a fresh run. | Versioned configuration, environment lock, seeds, run manifest and comparison report |
| R3 | A model performance comparison dashboard | Open a local report with both models side by side, cohort and fold counts, paired differences, uncertainty, warnings and run provenance. | Offline HTML and browser checks against the aggregate results |
| R4 | ROC curves, confusion matrices and performance metrics appropriate to the selected endpoint | Display receiver operating characteristic (ROC) curves and labeled confusion matrices for a supported classifier. Show the threshold rule, denominators, class balance and uncertainty alongside the primary metric. | Tested metric tables, plotted values and an endpoint-specific interpretation |
| R5 | Exportable publication-quality figures and tables | Regenerate the comparison, cohort flow and diagnostic plots from the recorded run. Insert a figure and a table into the paper draft and slides without retyping values. | Vector and raster figures, editable tables, captions and a file manifest |
| R6 | A repeatable demonstration for your supervisor | A second agent follows the runbook twice, including an offline replay, and traces the displayed results back to the same validated inputs. | Timed script, recording of checks and timings, troubleshooting guide and verified replay package |

R1–R6 implement [#492](https://github.com/AdamCankaya/PhDNeural/issues/492). Supporting work supplies the [endpoint and literature review](https://github.com/AdamCankaya/PhDNeural/issues/491), the [five-study feasibility record](https://github.com/AdamCankaya/PhDNeural/issues/493) and [Paper 1 methods](https://github.com/AdamCankaya/PhDNeural/issues/494). Keep those issues open for their full Spring scope.

## Start with access and a defensible prediction question

The existing [sample downloader](../../scripts/download_tcga_brca_sample.py), [matching utility](../../scripts/build_brca_longitudinal_matching.py) and [toy training script](../../scripts/train_toy_nas_cpu.py) exercise the plumbing on small samples. Their case limits, requirement for paired assays where applicable, fallback labels and demonstration metrics are unsuitable for the preview. Keep those paths available for smoke tests. Create a separate research path that rejects their manifests.

### Data and access register

| Source | Codex work and access check | Fallback or boundary |
|---|---|---|
| [GDC TCGA-BRCA](https://portal.gdc.cancer.gov/projects/TCGA-BRCA) cases, diagnoses and biospecimens | Query the [GDC API](https://docs.gdc.cancer.gov/API/Users_Guide/Search_and_Retrieval/) for open records. Verify field meanings, joins, observation times, primary tumor status, distinct people and supported outcomes. Save release, query, retrieval time, file versions and checksums. | Reuse a verified, permitted snapshot if the service is unavailable. Quarantine conflicts or uncertain dates. Never infer timing from sample type rank. |
| One open molecular assay | Evaluate [STAR gene expression quantification](https://docs.gdc.cancer.gov/Data/Bioinformatics_Pipelines/Expression_mRNA_Pipeline/) first. Verify the workflow, units, gene identifiers, specimen provenance, file access flags and overlap with eligible labels. Estimate disk, RAM, download time and CPU runtime before scaling. | If unusable, assess a single compatible open methylation platform under the same rules before training. Record why the first assay failed. Do not require paired modalities or serial samples. |
| [GDC access policy](https://gdc.cancer.gov/access-data/data-access-processes-and-tools) and local use restrictions | Request only open files without credentials. Record usage, acknowledgement, storage and redistribution requirements. Keep raw files, participant keys, full manifests, fitted objects and individual predictions in approved, ignored storage. Test the export allowlist for sensitive fields and small cells. | Exclude controlled files. Document any missing institutional review, permission, storage or compute as an external dependency. Agents can prepare a request and record its status. They cannot grant access, sign agreements or attest to approval. |
| [Other Spring cohorts](../data/cohort_inventory.md) | Review RA GSE42861 patient counts, ADNI agreements and visit alignment, KORA F4/FF4 eligibility and GSE184050 alternative, and Parkinson’s GSE111629/GSE145361 overlap and assay compatibility. Record evidence links, review dates, available counts, unknowns, alternatives and next access step. | Use permitted metadata. Keep other cohorts outside the BRCA run. Pending access remains visible in the [framework decision](SHARED_FRAMEWORK.md) and does not block an eligible BRCA preview. |

### Endpoint decision before model fitting

1. **Audit without model scores.** Produce a flow from files to unique people, eligible primary specimens, available baseline assay, valid label and final cohort. Give each exclusion a reason. Reconcile totals, repeated aliquots, missingness, class counts and site distribution. Choose one specimen per person by a deterministic rule independent of the outcome. Keep a private record of each join.
2. **Test a candidate, then decide.** Start with overall pathological stage classification from a baseline tumor assay. Resolve `ajcc_pathologic_stage` versus `ajcc_pathologic_tumor_stage` against the [GDC dictionary](https://docs.gdc.cancer.gov/Data_Dictionary/viewer/) and observed schema. Distinguish overall stage from T category. Check staging editions, substages and timing. Exclude or flag ambiguous, missing and conflicting values. A contemporaneous stage classification describes patients with breast cancer. It cannot establish future cancer risk or screening performance.
3. **Choose one supported task.** Rank candidates by documented label meaning, credible assay timing, independence from predictors, class support and attainable precision. Specify any clinically justified grouping before performance is known. Estimate validation counts and expected interval widths under the proposed split. Record a numerical precision target, minimum class counts and the rule for reducing fold count before fitting. Preserve a clinically meaningful outcome even if fewer folds are needed. If no candidate qualifies, record the shortfall and continue with clearly labeled fixture tests only.
4. **Freeze the decision.** Codex writes a dated, versioned endpoint card with the population, prediction instant, observation window, assay, mapping, exclusions, eligible fields, primary estimand, positive class or class order, operating rule, precision rationale and independent test policy. Attach alternatives considered and evidence for the selection. Record any required domain review separately and leave unresolved decisions flagged. Freeze the card and split policy before training. A new definition requires a versioned amendment and a new run.

## Delivery schedule and file ownership

Dates are completion targets. Each row can be assigned to a Codex agent with the named inputs, files and check. Paths below are relative to `BASIL/` unless marked otherwise. New paths and commands are proposed interfaces. The integrating agent owns shared configurations, entry points, CI, release checks and cross-links. At most three agents write concurrently, with one writer per file. Hand off by commit and evidence path.

| Due | Work item and dependency | Agent output and completion check |
|---|---|---|
| 8 Jan | **A1 · Access and inventory** · R1 | Add a research inventory under `src/data/adapters/brca/` and a private snapshot manifest. Start the access register in `docs/data/`. Test open-only retrieval, pagination, restart, checksum failure and a missing file. Reconcile distinct participants across pages. |
> **A1 status - 2 January 2027.** A1 engineering and synthetic verification are complete. Formal scientific and governance acceptance is on hold pending qualified independent human reviewers. See the [R8 acceptance matrix](../../verification/R8.md). Continue A2 endpoint preparation and synthetic engineering only. Do not freeze the endpoint or begin patient-level research. Reopen A1 source verification when qualified human reviewers join and applicable access is documented.

| 22 Jan | **A2 · Endpoint and feasibility** · A1, R1/R4 | Complete the decision above in `experiments/brca/endpoint.md` and a machine-readable schema. Save exclusion counts, a feature allowlist and a precision worksheet. Test accepted and rejected labels against hand-checked examples. Record a clear proceed or blocked decision. |
| 5 Feb | **B1 · Research loader** · A2, R1 | Implement the BRCA adapter and review `src/data/brca_dataset.py`, `clinical_time.py` and the registry with the integrator. Validate join cardinality, time units, identifiers, feature order, dtypes, dimensions and missing values. Test duplicate specimens, unknown stage and impossible dates. |
| 12 Feb | **B2 · Patient partitions** · A2, R1/R2 | Add `src/data/splitting/`. Reserve the independent test partition once, then create deterministic grouped development folds. Restrict the training process to the development manifest. Prove zero patient overlap, identical assignments after row shuffling and hard failure on infeasible strata. |
| 19 Feb | **B3 · Preprocessing** · B1/B2, R1/R2 | Add `src/data/preprocessing/`. Fit imputation, filtering, scaling, ranking, encoding and any batch adjustment only on training patients within each fold. Persist the fitted feature order and fit membership privately. Perturb validation features and verify that training statistics and selected features are unchanged. |
| 26 Feb | **C1 · Two models** · B3, R1/R2 | Add `src/models/brca_baselines.py` and tests. Implement regularized elastic net and a fixed MLP with a common probability interface. Freeze architecture, penalty, epochs, optimizer, seeds and resource limits. Check probability bounds, class order, finite loss and fresh initialization per fold. |
| 5 Mar | **C2 · End-to-end run** · C1, R1/R2 | Integrate `scripts/run_brca_preview.py`, `experiments/brca/preview.yaml` and an environment lock. Execute on eligible data. Verify one out-of-fold prediction per person per model per seed, with equal patient sets and no test access. Save runtime, peak memory, failure log and hashes. |
| 12 Mar | **C3 · Evaluation** · C2, R4 | Build `src/evaluation/brca.py` against the frozen metric rules below. Independently recompute metrics from a hand-calculated fixture. Require valid class support, paired predictions, correct matrix totals and a reproducible uncertainty calculation. |
| 19 Mar | **D1 · Dashboard** · C3, R3/R4 | Create `scripts/build_brca_report.py` and report templates. Validate both models, plots, fold filters, provenance and warning states in an offline browser. Reject stale, partial, smoke or mixed-run inputs. |
| 26 Mar | **D2 · Exports** · C3/D1, R5 | Create `src/reporting/exports.py` with layout and content tests. Render tables and plots from the same aggregate file as the dashboard. Check every displayed value and inspect paper-width and slide-size renders. |
| 2 Apr | **E1 · Independent reproduction** · D2, R2/R6 | A fresh agent installs from the lock, replays the snapshot in a clean workspace and compares run manifests, scores, figures and tables. Record exact differences and repair any mismatch outside the frozen tolerance. |
| 9 Apr | **E2 · Documentation and slides** · E1, R3/R5/R6 | Finish the runbook, wiki and both committee decks below. Verify every command, link, caption and visible value against the candidate release. |
| 16 Apr | **E3 · Rehearsal** · E2, R6 | Time a complete supervisor walkthrough and a replay with the network disabled. Deliberately break a checksum and remove an artifact. Verify useful failure messages and recovery without substituted data. |
| 23 Apr | **E4 · Release candidate** · E3 and writing track, R1–R6 | Freeze the candidate revision, rerun all checks and resolve review findings. Package the runbook, dashboard, exports, slide decks, manuscript and acceptance report. Log remaining blockers and reserve the final week for repairs. |
| 30 Apr | **E5 · Delivery** · E4, R1–R6 | Repeat the demo at the frozen revision, verify the package on a clean machine or workspace and record each acceptance result with an evidence link. Hand off the local package and Spring feasibility brief. |

## How to verify the comparison

### Reproducible training

- Use a CPU reference configuration. Pin the interpreter and dependencies, record the OS, hardware, thread count and random seeds, and keep data and code versions separate. Freeze numeric tolerances before the first comparison. Require identical patient assignments, labels, feature identities, class order and integer counts. Compare probabilities, scores and interval bounds within the documented tolerance.
- Keep the two baseline settings fixed. If a learned decision such as early stopping, calibration or threshold selection is essential, use an inner partition of the outer training patients. Score the outer validation fold once with that decision frozen. Keep the test partition inaccessible to fitting, evaluation, reporting and demo commands.
- Store a private run record keyed by revision, data snapshot, endpoint, split, model, fold and seed. Reject incompatible caches, mixed versions and incomplete runs. Record convergence failures. Never drop a failed fold to improve a summary. A second run must rebuild the fitted objects from scratch.
- Add regression tests under `tests/` for identity overlap, out-of-order labels, target fields, sample type and future observations entering features, empty or single-class folds, all-missing columns, non-finite outputs and synthetic fallbacks. Use a deliberately corrupted fixture for each failure. Verify that changing death, follow-up or endpoint fields leaves the allowed feature matrix unchanged or triggers rejection.

### Metrics, dashboard and exports

Choose the applicable row at A2 and specify one primary metric, direction, decision rule and interval method. The candidates below are starting points. Record a reason for any change before fitting.

| Endpoint | Performance views and checks |
|---|---|
| Binary classification | Plot both ROC curves with AUROC. Add a precision–recall curve and average precision with the prevalence reference. Report sensitivity, specificity, positive predictive value, balanced accuracy, Brier score and a calibration plot where supported. Use a prespecified threshold for count and row-normalized confusion matrices. |
| Multiclass or ordered classification | Use per-class one-versus-rest ROC curves with support and macro AUROC where defined. Display per-class recall, macro F1 and labeled count and normalized confusion matrices with a fixed decision rule. Add a prespecified ordinal error measure for ordered labels. |
| A different outcome supported by the audit | Document why the classification views would mislead. For a censored outcome specify the horizon, risk set, censoring assumptions, appropriate time-dependent discrimination and calibration, and compatible models. Treat this as a scope change with a revised feasibility check before fitting. Never count early censoring as a negative or fabricate a confusion matrix. |

Use paired out-of-fold predictions and report the MLP minus elastic net difference with its direction. For classification, prespecify a participant-level paired bootstrap with 95% intervals conditional on the fitted development models. Resample the same people for both models, keep repeats together and show fold and seed variation separately. Define handling of undefined resamples and metrics in advance. Report limitations of conditional intervals. Never treat seeds or repeated visits as independent patients.

The dashboard should open on the two-model summary, with the cohort flow, endpoint definition, split design, validation counts and run ID visible. A fold selector must update both models and all denominators together. Add a clearly labeled exploratory banner, units, class order, threshold and uncertainty. Reconcile the sum of each confusion matrix with its validation population. Distinguish a missing metric from zero. Allow only vetted aggregates in the offline report, including plot data and embedded HTML. Inspect exports for small cells, embedded identifiers, secrets and local paths.

Export editable CSV and LaTeX tables, vector PDF or SVG figures and 300 dpi or higher PNGs at the intended print size. Include descriptions, standalone captions, legible labels, consistent rounding, color-blind-safe line styles and grayscale checks. Verify the files open offline, preserve fonts and show no clipping. Store the run ID, units, denominators, generation command and checksum for each output. Test that the dashboard, manuscript and slides all use the same aggregate values.

## Writing and presentation work in parallel

| Target | Codex assignment | Acceptance evidence |
|---|---|---|
| Dec–Jan | **W1 · Manuscript and rationale.** Extend the [Paper 1 starter](../../papers/PAPER_1_BRCA.md) using the [IEEE outline](../../papers/BRCA_TCGA_NAS_vs_BASIL_IEEE_Outline.docx). Draft the motivation and introduction. Build a literature matrix from the [bibliography](../../papers/PAPER_1_REFERENCES.bib) covering BioNAS, AMBER, P-NET and the 2026 sparsity study. | For each source record the prediction task, prior, control, evaluation design, finding and gap. Check every claim and citation against the original paper. |
| 26 Feb | **W2 · Questions and protocol.** State the July question about strict pathway search (D) versus degree-matched random search (C). Specify the planned effect direction, meaningful margin, uncertainty and resource controls. Keep adaptive search (E) in the later algorithm study. | A reader can distinguish the two-model April demonstration from the planned benchmark. Link the versioned endpoint card, unresolved items and hypotheses. |
| 26 Mar | **W3 · Cohort and methods.** Draft the data source, eligibility, exclusion flow, preprocessing, model settings, grouped evaluation and reproducibility subsections. Add table and figure slots with captions and a limitations paragraph. | Check every factual statement against A1–C3. Leave pending results explicitly marked. Insert only verified exploratory exports from D2 into a separate preview subsection. |
| 9 Apr | **W4 · Documentation.** Update `README.md` in BASIL, the root project overview and the wiki sources `Data-Acquisition-BRCA.md`, `Workflow.md` and `Code-Map-and-Status.md`. Add `docs/BRCA_PREVIEW_RUNBOOK.md` covering access, installation, command examples, expected files, troubleshooting, limitations and safe replay. | Run all examples on a clean checkout. Verify links, prerequisites and what requires a private snapshot. Clearly separate the smoke, research, project timeline and results dashboards. |
| 9 Apr | **W5 · Presentations.** Update `docs/presentations/build_committee_intro.py` and regenerate `BASIL_Thesis_Committee_Intro.pptx` and `BASIL_Thesis_Committee_Intro_Short.pptx`. Cover the question, cohort flow, leakage controls, two-model plots, limitations, demo steps and July comparison. | Open and render both decks. Check every slide for overflow, readability, working links, captions, provenance and agreement with the dashboard. Include a short speaker script and offline fallback slides. |
| 16–23 Apr | **W6 · Research handoff.** Reconcile the paper, runbook, slides and [dissertation draft](../dissertation/DISSERTATION_DRAFT.md). Draft five endpoint cards and a decision brief on cohort feasibility, access gaps, one assay per study, independent adapters and test policy. | Attach source dates, evidence, risks and unresolved review items. Include a synthetic second-adapter check with different features to show the evaluator can be reused. Prepare the May methods and protocol checklist with no implied sign-off. |

## Supervisor demonstration and release check

The integrating agent implements and documents the following command contract. These commands describe the intended April interface. Run them from the repository root with an authorized local snapshot. Enter the run ID printed by the training command when prompted.

~~~powershell
.\.venv\Scripts\python.exe BASIL/scripts/run_brca_preview.py audit --config BASIL/experiments/brca/preview.yaml
.\.venv\Scripts\python.exe BASIL/scripts/run_brca_preview.py train-evaluate --config BASIL/experiments/brca/preview.yaml
$runId = Read-Host "Training run ID"
.\.venv\Scripts\python.exe BASIL/scripts/build_brca_report.py --run-id $runId --offline --export
.\.venv\Scripts\python.exe BASIL/scripts/run_brca_preview.py verify --run-id $runId
~~~

**Ten-minute walkthrough.** Allow two minutes for cohort eligibility and exclusions, two for the split and feature checks, three for paired results and diagnostics, two for exporting a figure and table, and one for limitations and the next experiment. Show the recorded full training time. If a live retrain exceeds the slot, replay a verified local run and show the independent rebuild report. Label replay explicitly.

**Release evidence.** Put an index in the package with R1–R6, writing outputs, revision, artifact paths, checksums, check status, run timestamps and known limitations. Require passing offline CI on fixtures, the two independent code reviews for leakage and test coverage, and a successful authorized rerun. Run the full suite with `.\.venv\Scripts\python.exe -m pytest -q --tb=short --maxfail=3` and compile with `.\.venv\Scripts\python.exe -m compileall -q BASIL/src BASIL/scripts BASIL/tests`. Keep cohort runs in an authorized session or approved runner. Never upload private inputs or run records to public CI.

**Decision on 30 April.** Mark the preview ready only when each criterion has evidence from the same eligible research run and the writing package agrees. A tied or worse neural model is an acceptable finding. If permissions, endpoint validity, class support, reproducibility or privacy checks fail, deliver the working components and a dated blocker report with the failed check, impact and next Codex action. Leave the research preview incomplete. A fixture demonstration can establish software readiness only.

Carry the reviewed methods and open questions into the **15 May feasibility review**. Keep the **31 July D versus C benchmark**, **15 August Paper 1 draft** and **15 November submission target** separate from April acceptance.
