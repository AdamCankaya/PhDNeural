# TCGA-BRCA source dictionary and join rules

**Release 46.0 · retrieved 21 December 2026 · A2 v1.0.0 provisional.** This is an audit projection for the [nodal endpoint](../../experiments/brca/endpoint.md). Refer to the archived, checksummed [case](https://api.gdc.cancer.gov/v0/submission/_dictionary/case), [diagnosis](https://api.gdc.cancer.gov/v0/submission/_dictionary/diagnosis) and [sample](https://api.gdc.cancer.gov/v0/submission/_dictionary/sample) definitions for exact wording. [GDC API fields](https://docs.gdc.cancer.gov/API/Users_Guide/Appendix_A_Available_Fields/) describe the search projection. Field names below are relative to the parent indicated. Numbers of children are per parent unless stated.

## Case and pathology

| Object | Fields and type | Meaning and eligibility |
|---|---|---|
| /cases | case_id and id, canonical UUID strings | Same identifier. Require both and group by case_id. A duplicate UUID or duplicate participant barcode halts the audit. |
| /cases | project.project_id, submitter_id, index_date, strings | TCGA-BRCA, complete TCGA participant barcode, Diagnosis. Check the full participant syntax and one-to-one crosswalk. |
| /cases | tissue_source_site.code, string | Two-character submission site code. Keep privately for distribution checks, never as a feature. |
| diagnoses[] | diagnosis_id, UUID string | Zero to many per case. Require unique identifiers across records. |
| diagnoses[] | diagnosis_is_primary_disease, Boolean and classification_of_tumor, string | Exactly one true record, classified primary. Multiple primaries, including discordant staging, are ineligible. Ignore subsequent, recurrent and metastatic diagnoses. |
| diagnoses[] | tissue_or_organ_of_origin, morphology, strings | Breast site in the explicit BREAST set and invasive /3 behavior. Record histology as audit metadata only. |
| diagnoses[] | days_to_diagnosis, signed integer days | Require 0 on the Diagnosis clock. Reject strings, floats and booleans. |
| diagnoses[] | prior_treatment, string | Require No for therapeutic agents before specimen collection. Unknown and missing are ineligible. This flag cannot prove absence of all preoperative interventions. |
| diagnoses[] | ajcc_staging_system_edition and ajcc_pathologic_n, strings | Require 7th and an exact [mapping](../../experiments/brca/endpoint.schema.json) key. NX, null, combined strings, blanks and unlisted values have no label. Never harmonize other editions implicitly. |
| diagnoses[] | ajcc_pathologic_stage, ajcc_pathologic_t, ajcc_pathologic_m, strings | Overall stage group, primary tumor extent, distant spread respectively. These are separate fields. The live diagnosis dictionary and search mapping omit ajcc_pathologic_tumor_stage. No alias or fallback is defined. |
| diagnoses[] | age_at_diagnosis, integer days or missing | Baseline information measured from birth. Audit completeness only. |
| diagnoses[].treatments[] | days_to_treatment_start, integer days or missing | Zero to many. Reject known starts before index or before known procurement. A negative offset may be clinically real and is outside this protocol. Missing starts stay flagged. |
| diagnoses[], demographic | days_to_last_follow_up, days_to_death in integer days, vital_status string | Outcome metadata only. No requirement for follow-up length or survival, no feature access. |

## Specimens and files

| Object | Fields and type | Meaning and eligibility |
|---|---|---|
| samples[] | sample_id UUID, submitter_id string | Many per case. Require globally unique sample UUID and full participant prefix. Accept the [01 primary code](https://gdc.cancer.gov/resources-tcga-users/tcga-code-tables/sample-type-codes) plus one vial letter. |
| samples[] | sample_type, tissue_type, tumor_descriptor, strings | Require Primary Tumor, Tumor and Primary together. Exclude blood, adjacent tissue, recurrent and metastatic material. |
| samples[] | preservation_method, string | Accept OCT or explicitly recorded Unknown for this provisional analysis. Exclude FFPE and missing or other methods. Quantify Unknown separately. |
| samples[] | days_to_sample_procurement and days_to_collection, integer days or null | Procedure yielding tissue and receipt at processing center respectively, relative to index. Both optional for this archival task only. Reject negative offsets, recorded receipt before procurement, invalid types and conflicting treatment ordering. Do not impute procurement from receipt, sample rank or diagnosis. |
| samples[].portions[].analytes[].aliquots[] | aliquot_id UUID, submitter_id string | Many descendants. Each linked UUID must resolve uniquely under a single specimen. Require the specimen barcode prefix on the full aliquot barcode. |
| /files | id, file_id UUID strings, file_name string, file_size integer bytes, md5sum hex string | Match IDs. Preserve original name in receipt. Read by UUID, verify length and GDC MD5, compute local SHA-256. Current STAR safety ceiling is 16 MB per response. |
| /files | access, state, data_type, experimental_strategy, data_format, analysis.workflow_type, analysis.workflow_version, strings | open, released, Gene Expression Quantification, RNA-Seq, TSV, STAR - Counts and populated workflow revision. Preserve version and data_release when returned. |
| /files.cases[] | case_id UUID, submitter_id string, project.project_id string | Require one matching case, full barcode and project. |
| /files.associated_entities[] | entity_type, entity_submitter_id strings and entity_id, case_id UUIDs | Require one aliquot with both UUIDs and exact aliquot barcode. Unmatched or ambiguous links halt the run. Do not attach every case sample to each file. |

For each person sort eligible links lexicographically by canonical lower-case sample_id, aliquot_id, file_id. Select the first before using any label, including in tie cases. This order is reproducible and has no temporal interpretation. A corrupt selected file blocks validation. Retain every verified file and the exact selected receipt hash privately.

## STAR TSV

The [GDC mRNA pipeline](https://docs.gdc.cancer.gov/Data/Bioinformatics_Pipelines/Expression_mRNA_Pipeline/) reports expression per gene. Check the GENCODE v36 comment, exact nine-column header and four leading STAR summary counters in order. Only unique versioned ENSG keys (including optional _PAR_Y) index measurements. Never substitute gene symbols or strip versions. Require identical gene order, finite nonnegative tpm_unstranded in transcripts per million and per-file TPM sum within 0.1% of one million as an audit guard. Keep zeros. An absent, negative or non-finite value fails verification. See the [feature register](brca_feature_register.md) for excluded fields.

The research CLI isolates raw records and UUIDs. Audit-stage verification does not implement B's model loader, reserve people, fit transformations or authorize C's models.
