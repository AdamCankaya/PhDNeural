# Optional static multitask baseline

The existing shared MLP, binary phenotype head and ordinal severity prototype are experimental scaffolds. The dissertation begins with one verified endpoint per disease. Enable a second head only where patient-level labels are valid and independently interpretable.

- Mask missing severity without converting it to an observed stage. Review the K−1 threshold design, monotonicity, missing-only batches and output shape before use.
- Restrict the clinical branch to information available at prediction. Exclude survival duration, censoring, future follow-up, target components and post-index observations.
- Validate every label mapping and pathway input against the signed study contract.
- Treat expert stacking and survival analysis as optional. The current out-of-fold placeholder cannot support evaluation.

[Remediation and tests](https://github.com/AdamCankaya/PhDNeural/blob/main/Bio-NAS/docs/plans/RESEARCH_INTEGRITY.md) · [Architecture decisions](Architecture-Decisions)
