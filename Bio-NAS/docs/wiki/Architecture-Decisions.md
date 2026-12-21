# Architecture decisions

## Decision 1 · Independent training

Use [one framework with disease adapters](https://github.com/AdamCankaya/PhDNeural/blob/main/Bio-NAS/docs/plans/SHARED_FRAMEWORK.md) subject to S1 sign-off. Share software and public versioned annotations. Isolate patient groups, fits, model weights, calibration and search state. Begin with one endpoint and assay.

## Decision 2 · Five comparisons

A provides classical baselines. B searches dense networks. C uses degree-matched random sparse graphs. D fixes curated membership. E adapts the fraction of retained connections. Include fixed-network and adaptive randomized controls. [Algorithm and tests](https://github.com/AdamCankaya/PhDNeural/blob/main/Bio-NAS/docs/plans/ADAPTIVE_SEARCH.md)

## Decision 3 · Evaluation

Define inputs known at prediction time and split participants before fitting any transformation. Develop on nested folds. Preserve final evaluation isolation. Report negative findings and uncertainty. [Integrity plan](https://github.com/AdamCankaya/PhDNeural/blob/main/Bio-NAS/docs/plans/RESEARCH_INTEGRITY.md)

## Decision 4 · Optional extensions

Use additional modalities, severity heads, stacking and longitudinal models only when data justify them. Clinical follow-up alone cannot establish repeated molecular measurements. Provision distributed computing after local profiling. See the [legacy MTL design](Static-MTL-Baseline).
