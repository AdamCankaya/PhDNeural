# Code map and status

The existing code provides CPU engineering demonstrations and partial research scaffolding. The [implementation backlog](https://github.com/AdamCankaya/PhDNeural/blob/main/Bio-NAS/docs/plans/RESEARCH_INTEGRITY.md) separates verified behavior from proposed work.

| Path under Bio-NAS | Current status | Next acceptance evidence |
|---|---|---|
| scripts/download_* and docker/entrypoint.sh | Tiny open BRCA, RA and aging runs. ADNI is a scaffold. | Eligible participants, permission and label audit |
| scripts/train_toy_nas_cpu.py | Small width comparison | Isolate demonstration outputs and record actual label source |
| src/data/brca_longitudinal_matching.py | Optional matching and exclusion reports | No required temporal model |
| src/data/base_multiomic_dataset.py and brca_dataset.py | Shared contract, incomplete loader | Validate alignments, masks, feature availability and split isolation |
| src/data/clinical_time.py | Legacy fields include future observations | Exclude post-index data from research predictors |
| src/config/disease_registry.yaml | Legacy BRCA mapping and placeholder entries | Resolve source fields and fifth-study key before use |
| src/models/static_mtl_model.py and losses.py | Optional prototype heads | Verify ordinal dimensions, monotonicity and missing-label behavior |
| src/pipelines/train_stacking.py | Unfinished out-of-fold predictions | Disable until implemented and tested |
| Proposed search engine | No complete research A-E comparison yet | Matched budgets, graph checks, frozen independent models |

## Next implementation priorities

1. Verify disease endpoints and protect participant splits, training-only preprocessing and smoke isolation.
2. Build static BRCA baselines, then the matched graph controls and an A-D benchmark.
3. Implement adaptive Track E and test independent adapters.
4. Validate frozen runs and reproduce the dissertation figures.

## Related pages

- [Static MTL Baseline](Static-MTL-Baseline) — two-task contract
- [Data Acquisition BRCA](Data-Acquisition-BRCA) — HDF5 layout spec
- [Architecture Decisions](Architecture-Decisions) — design rationale
