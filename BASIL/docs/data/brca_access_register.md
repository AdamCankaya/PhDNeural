# TCGA-BRCA open data access register

Audit started 2026-12-21. The project inventory client queries the GDC Files endpoint with project `TCGA-BRCA` and `access=open`; it requests file UUID/name, checksum, size, assay/workflow and nested case/sample identifiers and descriptors. It does not retrieve assay contents or controlled records. The snapshot is expected to contain identifiers and must stay in approved private storage.

## Evidence and current state

- GDC API Search and Retrieval documentation describes the files endpoint, pagination (`from`, `size`) and file metadata including access and MD5: https://docs.gdc.cancer.gov/API/Users_Guide/Search_and_Retrieval/
- GDC documentation confirms open and controlled are distinct access states: https://docs.gdc.cancer.gov/Data_Portal/Users_Guide/Repository/
- GDC project summary reports TCGA-BRCA, 1,098 cases, nine disease types and several assay categories; this is a portal summary, not an eligible analytic cohort count: https://docs.gdc.cancer.gov/Data_Portal/PDF/Data_Portal_UG.pdf#page=39
- A live API request was attempted from the project environment on 2026-12-21 but local socket policy denied it (`WinError 10013`). No cohort counts, file availability, or current GDC release are claimed from that attempt.

## Pending checks

Run `GdcInventoryClient.fetch()` in an authorized environment and retain the timestamped snapshot privately. Record response pagination total, unique file count, distinct case IDs and participant barcodes, STAR workflow/file counts, sample provenance, file checksums and release/context metadata. Metadata search alone cannot establish clinical label validity, specimen timing, tumor status, assay-label overlap, or prediction eligibility. Do not train until the A2 endpoint audit resolves those items.

Raw files, snapshots, participant keys, full manifests and individual-level records must not be committed or published. Only reviewed aggregate counts may enter public documentation, with small-cell disclosure review.
