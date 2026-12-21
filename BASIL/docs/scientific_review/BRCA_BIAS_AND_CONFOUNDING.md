# Why internal accuracy could mislead

[Source key and aggregate evidence](README.md) · [R1–R3](SCIENTIFIC_RISK_REGISTER.md) · [Planned challenges](BRCA_SENSITIVITY_ANALYSIS.md)

## Population and selection

The target is conditional on inclusion. Require one primary breast diagnosis at day zero, invasive morphology ending /3, AJCC 7, prior treatment recorded No, supported pathology, and a linked open primary RNA assay. Use one case per complete participant identity. The 401 reported matches represent about 37% of the common screen. Single-edition selection can also select calendar period, center and treatment practice. Open tissue availability and complete staging may depend on disease extent and care pathways. The 52.1% positive share describes this subset only.

A plausible selection mechanism is that center and tumor extent both affect tissue availability. Conditioning on availability can associate center with extent even without such an association in the source population. Center-specific handling can then predict recorded N indirectly. Case mix may also influence subtype and nodal burden. These paths matter for transport and mechanistic claims even when the conditional prediction task is correctly implemented.

## Threats and discriminating checks

| Mechanism | Evidence or uncertainty | Interpretation if unresolved |
|---|---|---|
| Differential verification | Sampling extent, sentinel versus additional dissection and pathology workup may differ. Their completeness is unknown. | Lower detection can shift small-volume positives toward recorded pN0. Differential errors can bias accuracy either way. Limit the endpoint to recorded categories. |
| Treatment and timing | Fewer than ten procurement dates. Median receipt 148 days after diagnosis. Missing treatment starts affect 84 participants. GDC distinguishes tissue procedure from center receipt (S2). | A therapy-related expression pattern could reflect care guided by staging. Neither preoperative availability nor untreated status is established. |
| Missingness | Missing dates, unknown storage and absent or ambiguous labels may track center and era. | No basis for assuming completely random loss. Report first-failure flow and overlapping missingness separately, with permitted aggregate contrasts only. Complete cases change the target. |
| Specimen choice | Code 01 with primary tumor descriptors, within-case aliquot linkage and ascending sample, aliquot, file UUID choice before outcomes. | Reproducibility does not ensure tumor purity or representative regions. Preserve provenance, multiplicity and failures. Never substitute a passing specimen after failure. |
| Storage and workflow | 195 Unknown and 206 OCT. Reported pN1–3 shares 47.2% and 56.8% respectively. Two STAR revisions in selected cases. | The 9.6 percentage-point gap flags potential case mix or batch signal. It cannot identify a causal preservation effect. Unknown is neither verified OCT nor evidence excluding FFPE. |
| Center concentration | Five of 31 submitting sites contribute 229 participants. Nineteen sites each contribute fewer than ten. S6 documents technical variation in breast RNA data. | Random patient folds can share center signals. Sparse or single-class sites limit separation of case mix and technical effects. A submitting site may differ from a treating hospital. |

## Leakage boundary

Exclude identifiers, file properties, ordering information, all clinical metadata, staging components, treatment, nodal assays, downstream follow-up and source/site variables. Permit only the verified ordered primary-tumor expression axis. Keep audit metadata in a separate restricted channel. For the 60,660 GENCODE v36 genes, STAR TPM is relative to the original gene set. Document units and any transformation. Subsetting a matrix does not recalculate abundance or remove compositional dependence (S2).

A direct target input, reused person or validation-informed filter invalidates the comparison. A subtype or immune signal genuinely present in expression may be a valid internal predictor. Its presence cannot prove a causal pathway. Evaluate technical proxies privately before extending claims. If site, workflow or treatment cannot be separated from labels, restrict interpretation or stop under the [sensitivity rules](BRCA_SENSITIVITY_ANALYSIS.md). Never fit a global batch correction, impute a reference category or replace absent dates with diagnosis day.
