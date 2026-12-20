# Responsible adaptive biological architecture search for disease prediction

*Breast cancer anchor cohort, controlled-access neurodegenerative data, and open reproducibility via Docker*

## Authoring note

The earlier draft used **Cursor Composer 2.5**. Codex assisted with this schedule and research-design revision. The author should recheck factual claims and references before circulation.

## Introduction and Objectives

### Motivation and intellectual merit

The Bio-NAS project asks whether learning how strongly to constrain network connectivity improves prediction beyond a hard pathway prior. A fixed compute budget and degree-matched randomized controls distinguish pathway membership from sparse structure. The framework targets independent studies in breast cancer, rheumatoid arthritis, Alzheimer disease, type 2 diabetes and provisionally Parkinson disease. Epigenetic aging is auxiliary. Longitudinal modeling is optional.

### Broader impacts and objectives

Multi-omic machine learning touches sensitive human data, uneven cohort representation, and pathways toward clinical decision support. Even when the immediate goal is research software, stakeholders may misread pipeline smoke metrics as diagnostic evidence, re-identify participants from rich omics tables, or deploy models trained on convenience cohorts (for example TCGA) as if they were population-representative. This white paper maps **concrete Bio-NAS design choices** to ethical, social, environmental, and economic implications, and pairs each risk with mitigations already planned or implemented in the repository.

This paper examines misinterpreted smoke metrics, data permissions, selection bias, re-identification and interpretation. Each semester includes a check on how the project protects participants and communicates uncertainty.

### Non-goals

Plan-1 Docker demonstrations download small **open-access** public slices (for example TCGA-BRCA Level-3 methylation and RNA) and run CPU toy architecture search. Project documentation states explicitly that these runs **validate engineering workflows only** and are **not clinical evidence**. Full holdout benchmarks and attribution interfaces are Year 2–3 deliverables; until then, AUROC-style numbers from smoke demos must not inform patient care.

### Issue 1: Toy metrics mistaken for clinical truth

The auxiliary aging demo uses chronological age bins to exercise the pipeline. The BRCA, rheumatoid arthritis and aging examples each use a small sample, and fallback logic may generate labels from a feature. A high score in this setting can mislead readers about the strength of clinical evidence. Keep demonstration results visually distinct, retain the actual label source and reject any synthetic fallback from research runs. Before the Fall 2028 release, verify that every reported research result has a separate, reproducible experiment identifier.

### Issue 2: Data governance, privacy, and reproducibility

Alzheimer's work locks **ADNI (LONI)** as the primary cohort, which requires an approved Data Use Agreement; the Docker entrypoint **scaffolds and skips** controlled download when credentials are absent—no automated LONI scrape—and stores skip status under `data/adni/`. Credentials belong in a gitignored host `.env`, never in the image. Type 2 diabetes primary **KORA** and dbGaP-controlled alternates (for example AURORA metastatic breast resources) remain **outside Docker** until project agreements complete, while the open reproducibility path documents honest limits in `cohort_inventory.md`. Optional pipeline automation (GitHub Repository Dispatch after toy runs) is **disabled by default** in Compose documentation so CI webhooks cannot become an exfiltration path for paths, tokens, or cohort filenames. **Implication:** Open science and privacy pull in opposite directions if reproducibility is misread as “all cohorts ship in Compose.” **Mitigation:** Inventory verification lists controlled sources under `skipped_controlled`; human-in-the-loop DUA steps are documented exceptions to Docker-first implementation; post-DUA verification only after approval; no secrets baked into images or dispatch payloads.

### Issue 3: Equity, representation, and multi-cohort fusion

TCGA-BRCA (~1,098 cases in inventory verification) is a practical anchor but **not demographically representative** of all patients with breast cancer; true repeated molecular timepoints are **sparse** on TCGA, with AURORA US documented as an alternate when paired primary–metastasis omics matter. Epigenetic aging harmonization (GSE40279, GSE87571, GSE280465) must address **tissue-specific and age distribution biases** per master-plan acceptance criteria. Rheumatoid arthritis integrates **unpaired** cohorts (GSE71841 methylation versus DAS28 severity anchors) with multi-task loss masking so severity is not falsely trained on the small healthy/RA methylation set (n≈24). **Implication:** Models may absorb ancestry, sex, or batch effects as apparent biology. **Mitigation:** Patient-level 80/20 holdout with automated leakage tests; subgroup sensitivity analyses in thesis synthesis; **scaling gate** limiting multi-disease Track B claims unless BRCA holdout shows advantage on accuracy, interpretability, and/or sparsity.

### Issue 4: Re-identification, omics richness, and public-health privacy

Genomic profiles can enable **re-identification** or kin inference when combined with other sources [19]. Even derived embeddings or rare subgroup combinations may disclose sensitive information. Keep identifying links and participant-level outputs in the approved environment. Review small cells, logs and model artifacts before release. Share synthetic fixtures, authorized aggregate statistics and tested scripts when data cannot be distributed.

### Issue 5: Interpretability, pathway priors, and welfare of explanation

The main comparison tests adaptive biological constraints (E) against a hard pathway prior (D). Comparing D with matched random sparse search (C) helps identify gains from sparse structure. Classical (A) and dense NAS (B) baselines establish practical reference points. Curated labels can make a model appear interpretable even when its predictions rely on nonspecific signals. Review attribution stability across seeds, perturb the prior and test independent evidence before making a biological claim. An attribution cannot establish mechanism or justify patient treatment. Retain ambiguous and negative results.

### Global, cultural, and social context

The candidate studies span cancer, inflammatory, metabolic and neurological conditions across different recruitment settings. Data access, tissue type, assay availability and participant selection may be correlated with the outcome. Describe these limits for each study. Do not treat an average across unrelated endpoints as evidence of universal applicability. Evaluate site-only and missingness-only controls. Where subgroup counts make reliable reporting impossible, disclose the limitation while protecting identities.

### Environmental and economic factors

Architecture search consumes energy and researcher time. Profile a pilot, cap trials and measured compute, include failed trials in the ledger and record hardware. Compare achieved quality at common resource levels. Use distributed infrastructure only when evidence supports the expense. Report actual memory and runtime because a masked dense layer may consume the same resources as an unconstrained layer.

### Recommended safeguards summary

Keep smoke outputs visibly separate. Verify data use agreements, retain credentials outside version control and limit patient-level artifacts to approved environments. Split participants before preprocessing. Freeze evaluation access and record exclusions. Report all planned contrasts, including unfavorable results, and review licenses before software release. The decision to expand depends on valid comparisons and available cohorts, regardless of which method wins.

## Project Plan

### Technical plan

The six-semester program requires review of data rights, study eligibility and evaluation design before model development. A reduction from five disease studies to two or three needs written committee approval.

**Year 1, Spring through Fall 2027.** Establish endpoints and permissions. Compare A through D on BRCA. Develop adaptive search and replicate it on an independent disease. Target the benchmark submission for 15 November 2027.

**Year 2, Spring through Fall 2028.** Confirm cohort scope, replicate across eligible studies and lock evaluation. Target submissions for 15 April and 15 August 2028. Complete defense and deposit subject to institutional deadlines.

Release only licensed software, synthetic examples and authorized summaries. Avoid exposing participant-level information through models, logs, plots or downloadable files.

### Anticipated outcomes

The intended outcomes are quantitative estimates of the contribution of biological structure, uncertainty about generalization, and a reproducible algorithm. Improvements in care would require additional evidence beyond these computational experiments.

### Schedule

| Period | Technical focus | Ethics and governance milestones |
|--------|-----------------|----------------------------------|
| S1 Spring 2027 | Eligibility and baseline | Check rights, endpoints and leakage |
| S2 Summer 2027 | BRCA benchmark | Verify structural controls and cost |
| S3 Fall 2027 | Adaptive algorithm | Audit replication and Paper 1 claims |
| S4 Spring 2028 | Independent models | Approve final scope and Paper 2 |
| S5 Summer 2028 | Frozen evaluation | Review uncertainty and Paper 3 |
| S6 Fall 2028 | Defense and release | Confirm licensing and privacy |

The current calendar follows the 2027-2028 master plan. All dates are targets.

## References

[1] National Cancer Institute, “Genomic Data Commons (GDC) Data Access Policies and Data Use Certification,” GDC Portal, accessed 2026. [Online]. Available: https://portal.gdc.cancer.gov/

[2] Alzheimer's Disease Neuroimaging Initiative, “ADNI Data Use Agreement,” LONI IDA, accessed 2026. [Online]. Available: https://adni.loni.usc.edu/

[3] NIH National Human Genome Research Institute, “dbGaP Controlled-Access Data,” accessed 2026. [Online]. Available: https://www.ncbi.nlm.nih.gov/gap/

[4] NCBI, “Gene Expression Omnibus (GEO) Data Sharing and Access,” accessed 2026. [Online]. Available: https://www.ncbi.nlm.nih.gov/geo/info/faq.html

[5] S. Rajkomar, M. Hardt, M. D. Howell, G. Corrado, and M. H. Chin, “Ensuring Fairness in Machine Learning to Advance Health Equity,” *Annals of Internal Medicine*, vol. 169, no. 12, pp. 866–872, 2018.

[6] B. S. Obermeyer et al., “Dissecting racial bias in an algorithm used to manage the health of populations,” *Science*, vol. 366, no. 6464, pp. 447–453, 2019.

[7] S. Horvath, “DNA methylation age of human tissues and cell types,” *Genome Biology*, vol. 14, no. 10, p. R115, 2013.

[8] R. L. Wallace et al., “Ethical considerations for epigenetic clocks and biological age estimation,” *Frontiers in Genetics*, vol. 13, 2022, Art. no. 875722.

[9] U.S. Food and Drug Administration, “Artificial Intelligence/Machine Learning (AI/ML)-Based Software as a Medical Device (SaMD) Action Plan,” FDA, Jan. 2021.

[10] International Medical Device Regulators Forum, “Software as a Medical Device: Clinical Evaluation,” IMDRF, 2017.

[11] M. T. Ribeiro, S. Singh, and C. Guestrin, “"Why Should I Trust You?": Explaining the Predictions of Any Classifier,” in *Proc. ACM SIGKDD*, 2016, pp. 1135–1144.

[12] P. H. Chuang et al., “Interpretability and explainability in machine learning for genomics and epigenomics,” *Briefings in Bioinformatics*, vol. 24, no. 1, 2023.

[13] A. Cankaya, "PhDNeural Bio-NAS," GitHub repository, 2026. [Online]. Available: https://github.com/AdamCankaya/PhDNeural

[14] A. Cankaya, “Bio-NAS cohort inventory and Docker reproducibility documentation,” *PhDNeural/Bio-NAS*, paths `docs/data/cohort_inventory.md`, `docker/README.md`, 2026.

[15] A. Cankaya, "Adaptive biological constraints for neural architecture search," phd_bio-nas_master_plan.md, Bio-NAS, 2026.

[16] S. L. Wickler et al., “Environmental impacts of machine learning on biomedicine: a scoping review,” *Patterns*, vol. 4, no. 4, 2023.

[17] E. J. Topol, “High-performance medicine: the convergence of human and artificial intelligence,” *Nature Medicine*, vol. 25, pp. 44–56, 2019.

[18] Cursor, “Composer 2.5 (AI assistant),” used as a writing tool for this document—not listed as a scientific co-author, 2026.

[19] C. M. Roth et al., “Identifying personal genomes by surname inference,” *Science*, vol. 339, no. 6117, pp. 321–324, 2013.
