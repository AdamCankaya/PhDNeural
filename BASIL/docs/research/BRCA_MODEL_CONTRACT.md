# BRCA development model contract 0.1.0

This provisional interface covers synthetic verification for [#492](https://github.com/AdamCankaya/PhDNeural/issues/492).
It consumes [B's fold contract 0.1.0](https://github.com/AdamCankaya/PhDNeural/blob/38ffefd5e9eb344042a04f6fa0b37a7be6a07962/BASIL/docs/research/BRCA_DATA_CONTRACT.md).
A2 has not frozen a prediction target or granted research approval. The library rejects research payloads.

## C1 · Two fixed CPU baselines

With `BASIL` on the import path, adapt an explicit synthetic development fold from B.

```python
from src.models.brca_baselines import Fold, fit_pair

fold = Fold(**development_fold.as_kwargs())
pair = fit_pair(fold, model_seed=31)
for fit in (pair.elastic_net, pair.mlp):
    assert fit.probabilities.shape == (len(fold.y_valid), len(fold.class_labels))
```

`Fold` accepts exactly the B keys. Both X matrices are finite NumPy float64 with identical ordered feature columns within a fold. The y arrays are one-dimensional NumPy Unicode names. Each partition must contain all declared classes. The participant tuples identify distinct people within and across partitions. The caller supplies ordered feature and class tuples, zero-based integer fold ID, split seed, snapshot ID, endpoint and split versions, and literal `is_synthetic=True`. Keep participant identifiers and predictions private.

The model seed is a separate explicit unsigned 32-bit integer. Each call builds fresh CPU estimators. Training labels map to integer positions by the declared order, including for two classes. Row i in each float64 probability matrix belongs to validation ID i. Column j corresponds to `class_labels[j]`. Rows must be finite in [0, 1] and sum to one within absolute tolerance 1e-8. Each fit returns its iteration count and final unpenalized mean training log loss. A convergence warning, invalid input or non-finite result invalidates the run. No model selection, early stopping, test path or cached fit is provided.

| Synthetic reference | Fixed settings |
| --- | --- |
| Elastic net logistic regression | SAGA, C 1, L1 fraction 0.5, intercept, tolerance 1e-4, maximum 2,000 iterations |
| MLP | One dense hidden layer of width 32, ReLU, K logits, full-batch cross-entropy, Adam at 0.01, 40 epochs |
| Execution | CPU float64, one native thread during fitting, serial calls, explicit seeds, no validation feedback |

The settings are engineering fixtures. Research settings, resource ceilings and replay tolerances need approval before a comparison. B owns prediction-time eligibility, training-only feature selection, alignment and leakage checks. C's additional name checks catch known target/identifier fields but cannot establish collection time or detect disguised values. A caller passing a mislabeled matrix can defeat any check based on metadata alone.
