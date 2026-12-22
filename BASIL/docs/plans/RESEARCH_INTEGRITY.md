# Research integrity and code remediation plan

> [Seven permanent roles](../agents/INVESTIGATOR_GUIDE.md) · [Operational workstreams](../agents/WORKSTREAMS.md). Agent 04 coordinates engineering and 07 coordinates approval evidence. STREAM-A-01 and STREAM-B-01 are operational priorities, separate from research milestones A1–E5. Only applicable human authorities can approve research.

**Owner** — Research software lead with endpoint review by a domain expert. **Window** — S1 Spring 2027 before benchmarking, with regression checks through S6. This is an implementation backlog. The smoke scripts and model scaffolds do not yet satisfy these controls. [Master plan](../../phd_basil_master_plan.md) · [Shared framework](SHARED_FRAMEWORK.md)

## 1. Block leakage before adding models

Document a prediction contract for every study. Include the population, prediction instant, label observation window, minimum follow-up where needed, permitted specimens, covariate availability, repeated-person key, excluded proxies, missingness codes and endpoint reviewer. Version the contract beside each adapter. Start with the BRCA task approved in S1.

| Priority and location | Required edit | Test that must fail before the fix |
|---|---|---|
| P0 · [Clinical fields](../../src/data/clinical_time.py) | Replace a shared feature list with a study-specific allowlist of fields known by prediction time. Keep survival days, death, censoring and final follow-up in outcome metadata only. Reject future collection dates. | Mutating days to death, last follow-up and event status must leave the feature tensor unchanged. Inject a post-index visit and reject it. |
| P0 · [BRCA tensor assembly](../../src/data/brca_dataset.py) | Replace the no-op label loop with explicit schema enforcement. Keep sample type, stage, direct target components and derived proxies outside the relevant inputs. Distinguish age at index from sampling age. Check time origin, sign and units before computing durations. | Assert exact column names, order, dtype and shape. Inject forbidden fields and unmapped timestamps. Verify years and days against a hand-calculated fixture. |
| P0 · [Registry](../../src/config/disease_registry.yaml) and [acquisition](../../scripts/download_tcga_brca_sample.py) | Resolve ajcc_pathologic_stage versus ajcc_pathologic_tumor_stage against the actual schema. Treat T category and overall stage as different concepts. Validate supported substages. Never assign unknown stage to the early class. | Known stage fixtures round-trip. Conflicting sources, stage X, nulls and unsupported formats produce explicit exclusion or loss masks and an audit count. |
| P0 · [Training scaffold](../../src/pipelines/train_stacking.py) | Split by participant before transformations. Group all repeated specimens, aliquots and visits. Audit cross-source duplicates and stratification feasibility. Separate final test IDs before search. | A repeated patient or overlapping subject between folds stops execution. An infeasible class count triggers a documented alternative instead of a silent random split. |

Also exclude target-defining DAS28, diagnosis, CDR, HbA1c, age or other direct predictors when they construct that study’s outcome. Clinical fields need endpoint-specific review even when absent from a generic denylist. Store only authorized summaries in logs.

## 2. Isolate demonstrations

- Mark [demo loading](../../scripts/train_nas_demo.py), [toy search](../../scripts/train_toy_nas_cpu.py), ADNI and mock entry points as smoke-only. Emit run purpose, actual label source, synthetic flag, eligible count, split method and whether fallback occurred. Record the actual target even when a clinical label was requested.
- Keep smoke outputs in a distinct namespace. Give demonstration figures a persistent warning. A research reader must reject smoke manifests, synthetic labels, single-class folds and unverified target sources before fitting. Prohibit importing toy loaders as the research pipeline. Verify that Docker can still exercise fixtures without creating research artifacts.
- In research mode remove feature-median and alternating-label fallbacks. Do not reuse the toy width sweep, ordered 75/25 split or its two-person validation winner as evidence. Test missing, empty, single-class, unknown and mixed real/synthetic labels for each cohort.
- Check [dashboard generation](../../scripts/build_dashboard.py), [entrypoint](../../docker/entrypoint.sh) and [entrypoint tests](../../tests/test_entrypoint_contract.py) with a fixture run that validates actual content, fallback warnings and disabled branches in addition to script names.

## 3. Fit preprocessing inside each training fold

1. Implement the [dataset contract](../../src/data/base_multiomic_dataset.py) and finish the BRCA loader. Use indexed tables or HDF5 as justified. Validate one-to-one specimen joins, modality masks, duplicate probes, unknown IDs, label alignment, feature order, dimensions and finite values. Reject empty datasets and unimplemented paths explicitly.
2. Fit imputation, variance filtering, feature ranking, scaling, categorical encoders, batch correction and any learned annotation selection on each inner training fold. Fit the final pipeline once on eligible development data after model selection. Store transformer hashes and fit IDs with that fold.
3. Perturb validation rows with extreme values, NaNs, novel categories and reordered features. Training means, selected probes, transformations and model choice inputs must be invariant to held-out test values. Handle all-missing and zero-variance columns deterministically. Test zero standard deviations, infinity and sparse columns.
4. Avoid unpaired RA fusion that makes cohort identity a label proxy. Test a model using only missingness, site and assay identity. Require cross-site sensitivity analysis or choose one assay if those shortcuts dominate. Do not convert synthetic sample IDs to independent patient identities.
5. Limit aging to an auxiliary benchmark. Chronological age cannot also be a predictor of an age label. If a derived clock is studied, fit it within training partitions and generate out-of-fold reference predictions. Do not describe reproducing a methylation-derived outcome as independent disease validation.

## 4. Correct incomplete models and configuration

| Component | Work and acceptance criteria |
|---|---|
| Registry and config loader | Retire the legacy down_syndrome placeholder with an explicit migration. Introduce a provisional Parkinson’s entry, keep epigenetic_aging auxiliary and ensure keys match paths and documentation. Validate AD, RA, T2D and Parkinson’s maps against data dictionaries. Disable unverified endpoints and reject empty active maps. Do not fabricate a common severity endpoint. |
| [Static model](../../src/models/static_mtl_model.py) and [losses](../../src/models/losses.py) | Use K−1 cumulative thresholds for K ordered classes, enforce monotonic cumulative probabilities or select a validated ordinal formulation, and check label bounds and logits. Test K=2 and K=4, all-missing severity, mixed masks, invalid targets, finite gradients and probability sums. Keep severity optional. |
| [Stacking](../../src/pipelines/train_stacking.py) | Raise an explicit unimplemented error until experts work. Replace all-zero placeholders with fold-local predictions, track exactly one prediction per eligible row, validate labels, masks and dimensions. Train meta-models only on out-of-fold expert outputs. Leave stacking and [Cox modeling](../../src/models/extensions/cox_prognostic.py) outside the core path. |
| [Early fusion](../../src/models/brca_early_fusion.py) and search | Distinguish fixed MLP baselines from actual topology search. Connect the validated features to the [five-track algorithm plan](ADAPTIVE_SEARCH.md). Require graph invariant checks, reproducible seeds and resource logging before large runs. |
| Clinical time and matching | Keep matching utilities optional. Sample type rank is an ordering convention. Do not treat it as an elapsed interval or invent follow-up at T=1. Test absent dates and repeated types. |

## 5. Verification and sign-off

Expand CI triggers to source, registry, Docker, tests and research manifests. The schedule revision adds path coverage and parser tests. Scientific regression tests still need implementation. Proposed suites cover clinical eligibility, preprocessing isolation, grouped splits, registry contracts, smoke rejection, loader validation, ordinal heads, stacking and graph budgets. Run offline fixtures on every change.

From the repository root run `.venv\Scripts\python.exe -m pytest -q --tb=short --maxfail=3`. Record environment and seed, fixture provenance, class counts, overlap report, exclusion totals, active features and reviewed failures.

**Gate.** Before S2 accept no unresolved leakage, target ambiguity, hidden substitution, unimplemented active loader or patient overlap. Run a deliberately corrupted fixture for each failure path. In S3 repeat on a second adapter, in S4 verify every retained study, in S5 log frozen evaluation access and in S6 reproduce from a clean environment. Never use a favorable score as a substitute for passing these checks.
