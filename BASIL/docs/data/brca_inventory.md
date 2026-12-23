# TCGA-BRCA inventory and exclusion flow

**21 December 2026 UTC · GDC release 46.0 · A1/A2**

[Acquisition register and replay](brca_access_register.md) · [Endpoint and decision](../../experiments/brca/endpoint.md) · [Comparison](../../experiments/brca/feasibility.md)

## Verified search and linkage

The full [TCGA-BRCA](https://portal.gdc.cancer.gov/projects/TCGA-BRCA) search returned 27,931 open files across categories, including 2,288 clinical-category files. File counts include multiple records per individual. The audit used the actual open case responses and the single requested STAR assay, without downloading all project categories or assuming every clinical file was a diagnosis.

| Unit | Observed | Interpretation |
|---|---:|---|
| Case UUIDs and unique participant barcodes | 1,098 | Exact one-to-one crosswalk across five pages |
| People with diagnosis records | 1,097 | 1,342 distinct diagnosis records. 182 people have multiple diagnoses. |
| Unique primary index diagnoses | 1,096 | Breast origin and invasive morphology, day zero on Diagnosis clock. Age at diagnosis available for 1,081. |
| Primary tumor samples in case metadata | 2,173 | Before molecular intersection, across the full biospecimen tree |
| Open STAR gene quantification files | 1,231 | 5,223,473,855 advertised bytes. 1,095 distinct people. Every file has one associated aliquot. |
| Primary-linked STAR files and aliquots | 1,111 | Exclude 120 non-primary files. 1,106 distinct primary samples link to 1,095 people. 11 people have multiple primary file observations. |
| People with primary STAR and any diagnosis | 1,094 | 1,093 match the index diagnosis before preservation and timing screens. |
| People with an OCT or Unknown primary STAR specimen | 1,093 | Outcome-independent specimen screen. 13 FFPE file observations excluded. Equal counts in adjacent rows do not imply identical memberships. |
| Primary diagnosis with known N across editions | 1,076 | Requires an identified nodal category. 410 clinical labels meet the AJCC 7 mapping before the other filters. |
| Primary diagnosis with mapped overall stage across editions | 1,072 | Of these, 412 have a 7th-edition label. No T substitution. |

The release contains three STAR workflow revisions. All reported file versions are 1. The revisions are `5d8c131bbff59fb0c969217fc1d44e6d1503cd1f`, `5a02c12930eb23436322a7494047b907b97570c5` and `470801dfbc085958058a5b50518e4f3a5e4721c3`. Preserve these distinctions for technical review. Two revisions contribute to the selected population. A common gene axis alone does not exclude batch effects.

## Participant flow

| Ordered screen | Removed | Remaining |
|---|---:|---:|
| Unique project participants | — | 1,098 |
| No eligible primary assay, invalid or missing index diagnosis, prior therapy or unknown prior status, or timing conflict | 25 | 1,073 |
| Missing or out-of-scope AJCC edition or invalid pathologic N | 672 | 401 |
| Validated assay and one provisional label per person | 0 | 401 |

The common exclusions include 15 people with prior treatment or unknown prior status. Other sparse reasons are combined for disclosure control. The private audit retains the exact first failed rule for each person. No exclusion depends on model scores, survival, subsequent diagnosis or length of follow-up. The final metadata screen gives 192 pN0 and 209 pN1–3. The [precision worksheet](../../experiments/brca/precision_worksheet.json) estimates allocation only.

## Timing and bias

The median processing-center receipt is 148 days from the index diagnosis in the selected group. This offset is unsuitable as a surgery date. Fewer than ten participants have a recorded procurement offset. The strict prospective question is unsupported. A retrospective comparison is conditional on clinical acceptance of the primary disease, tissue and prior-treatment evidence. Negative treatment offsets are conservatively excluded as out of scope, even though earlier treatment may be clinically possible. This may limit generalizability.

Thirty-one submitting sites contribute. Nineteen have fewer than ten eligible participants each. Site cross-tabs remain private. Preservation is unknown for 195 people, with the remaining 206 coded OCT. The observed class proportions differ between these strata. Do not expose site, preservation, workflow, specimen codes or file properties to either model. See the [feature register](brca_feature_register.md) for required controls.

## Assay evidence

The complete run verified 1,111 primary TSVs totaling 4,713,913,640 bytes. All passed the GDC size and MD5 checks, GENCODE v36 header and exact gene-axis review, TPM column checks and normalization guard. The run checked 67,393,260 expression values including people subsequently excluded. All files have the same 60,660 ordered unique versioned gene identifiers. The [provenance contract](../../experiments/brca/provenance.json) records the SHA-256 of this axis.

The sealed audit contains 1,098 participant decisions and 401 unique eligible participant, file and pathology links. Every eligible record carries source evidence and a clinical label, with zero synthetic records or fallback outcomes. A2 remains provisional. Audit authorization does not extend to splitting, training or scientific release.

On 21 December 2026 the offline replay of the [audit implementation](https://github.com/AdamCankaya/PhDNeural/tree/b2cdd183ca4ca4607d8ca20dc25ec53674dbac10/BASIL/src/data/adapters/brca) reproduced all private evidence and aggregate counts. This was a same-environment replay. Cross-environment verification and the independent research gate are separate outstanding checks.
