# Related work synthesis

## What would count as a new search method?

Search space, selection strategy and performance estimation are distinct design choices [@Elsken2019]. AMBER automated sequence model design [@AMBER], and DNAS applied ant-colony search to cancer expression subtyping [@Sun2023]. BioNAS is a stronger objection to a broad originality claim. Its controller optimizes predictive fit alongside a measure of biological knowledge agreement [@BioNAS]. A study that merely adds biological guidance to search would inherit this precedent.

The relevant distinction is the decision being adapted. Hyperband changes the resources a candidate receives [@Li2018]. A knowledge penalty changes the incentive to agree with a prior. BASIL proposes changing how many prior edges a candidate retains under a specified edge budget. The scientific issue is whether learning this quantity improves held-out performance relative to applying a fixed constraint. An equivalent scalar search or alternative controller would weaken an algorithmic claim.

## What could an apparent pathway advantage mean?

PASNet organizes genes into pathway structure for glioblastoma prognosis [@Hao2018]. P-NET uses a biological hierarchy for prostate cancer discovery [@Elmarakeby2021]. Their tasks make them useful architectural precedents but poor sources of expected BRCA performance. Caranzano and colleagues show that randomized structures can perform comparably and can also recover similar feature rankings [@Caranzano2026]. Sparsity may explain gains attributed to biology. A pathway name attached to an influential hidden unit cannot independently validate its biological interpretation.

This motivates two separate questions. Holding search and topology constraints constant, does real membership help? Holding the annotation source constant, does learning retention help? A gain on the second question could arise through a more flexible search. Apply the same adaptive procedure to randomized priors before attributing a gain to biological knowledge.

## Does the breast cancer task have adequate signal?

TCGA described breast cancer heterogeneity through integrated molecular characterization [@TCGA2012]. The ability to distinguish molecular subtypes does not imply that primary tumor expression separates recorded nodal categories. Shriver et al. detected no expression differences for nodal status in their overall or subtype analyses [@Shriver2014]. Dalton and Rakha found limited discrimination across three cohorts [@Dalton2025]. Different questions yield apparently more encouraging evidence. Dihge et al. evaluated clinical, expression and combined predictors [@Dihge2019]. Li et al. constructed an axillary nomogram that included clinical information [@Li2023]. Neither combined estimate supplies an RNA-only target. Different staging conventions and potential reuse of TCGA participants further limit comparison.

A weak signal makes a controlled negative result informative about this assay and setting. Failure of all models on an imprecisely estimated endpoint would give little information about search across other diseases.

## How much complexity can a study support?

Elastic net regularizes correlated predictors [@Zou2005]. Conventional comparators remain important because deep models need not outperform simpler alternatives even in genomic studies with large source cohorts [@Dong2022]. Pooled feature screening [@Ambroise2002] and evaluation on data used for selection [@Varma2006] can exaggerate performance. Small sample validation compounds these problems [@Vabalas2019]. In low-signal tasks, rankings across different fits may also depend on class composition [@Parker2007].

Representation learning introduces additional sources of fitted information. MOFA extracts latent structure across modalities [@Argelaguet2018]. Transfer learning can use other tumor types to inform representations [@Sevakula2019]. These approaches require explicit controls for the origin of every fitted representation. The current plan permits one assay and trains separate disease models. Repeating the framework is evidence about recurrence of effects, subject to study selection. It cannot demonstrate transfer to a new disease.

## Integrity as a reporting constraint

Synthetic augmentation and fixture testing answer separate questions. Wahler et al. evaluated augmentation against simple imbalance corrections [@Wahler2024]. That study supplies no permission to combine fixtures with research. Project P0 governs isolation. Apply relevant reporting items from TRIPOD+AI [@Collins2024] and state why clinical deployment items do not apply.

See [claim appraisal](literature/APPRAISAL.md) for what remains unverified.
