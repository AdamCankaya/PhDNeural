# Dissertation Question Bank

Prospective practice prompts grounded in the [master plan](../../../phd_basil_master_plan.md) and [adaptive search plan](../../plans/ADAPTIVE_SEARCH.md). Questions do not assert findings. Difficulty levels range from foundational (1) to adversarial examination (5). Adapt to current approved scope and available evidence.

| ID | Topic | Level | Discipline | Question | Expected evidence |
|---|---|---:|---|---|---|
| Q01 | Originality | 5 | Scholarship | What precise algorithmic contribution remains after comparison with BioNAS, AMBER, P-NET and adaptive constrained methods? | Verified literature matrix, formal distinction, limitations |
| Q02 | Originality | 4 | Scholarship | Which part is new: retention selection, search allocation, controls or evaluation? | Prior-art synthesis, ablations, explicit claims |
| Q03 | Originality | 3 | Scholarship | How will you avoid calling a useful integration a novel algorithm without evidence? | Claim-to-literature mapping, examiner-reviewed wording |
| Q04 | Originality | 5 | Scholarship | If adaptive retention is not novel, what defensible contribution remains? | Revised contribution options and evidence boundaries |
| Q05 | Motivation | 2 | Research methods | Why study biological constraints in architecture search? | Research gap, testable questions, scope |
| Q06 | Motivation | 4 | Research methods | What result would make you recommend against biological constraints? | Falsification criteria and prespecified comparisons |
| Q07 | Motivation | 3 | Research methods | Why does the project separate prediction from biological interpretation? | Distinct estimands, metrics and limitations |
| Q08 | Motivation | 5 | Research methods | What valuable contribution remains if conventional models perform best? | Reproducible benchmark, negative-result value, cost analysis |
| Q09 | Literature | 3 | Scholarship | How do BioNAS, AMBER and P-NET differ in their use of biological structure? | Verified papers and comparison matrix |
| Q10 | Literature | 4 | Scholarship | Which published result most challenges the premise of this work? | Verified source, methods comparison, applicability limits |
| Q11 | Literature | 2 | Scholarship | How will you distinguish precedent from analogy in interdisciplinary literature? | Source traceability and claim classification |
| Q12 | Literature | 5 | Scholarship | What evidence would show that the claimed gap is already addressed? | Search strategy, inclusion criteria, updated review |
| Q13 | Data quality | 3 | Data science | How will identifiers and pathway annotations be reconciled? | Versioned mapping, ambiguity and coverage audit |
| Q14 | Data quality | 4 | Data science | What does the unit of analysis become when people contribute repeated samples? | Cohort-specific inclusion rules and patient-level manifest |
| Q15 | Data quality | 5 | Data science | How could cohort selection create an apparently strong result? | Flow diagram, exclusions, site and missingness analysis |
| Q16 | Data quality | 2 | Data science | How will you separate preliminary engineering evidence from research evidence? | Provenance, labels, eligibility and reproducible artifact boundaries |
| Q17 | Clinical endpoints | 4 | Biomedical research | How are index date, outcome, prediction window and assay defined for a study? | Approved endpoint card and source definitions |
| Q18 | Clinical endpoints | 5 | Biomedical research | Could endpoint components or later follow-up leak into baseline inputs? | Feature allowlist, temporal audit and leakage tests |
| Q19 | Clinical endpoints | 3 | Biomedical research | What makes a proposed endpoint clinically or scientifically meaningful? | Literature, construct definition and qualified review where needed |
| Q20 | Clinical endpoints | 2 | Biomedical research | Why must each disease study have its own endpoint and assay rationale? | Study-specific endpoint cards and framework plan |
| Q21 | Experimental design | 5 | Statistics | What is the strongest argument against the central hypothesis? | Alternative explanations, falsification test and uncertainty |
| Q22 | Experimental design | 4 | Statistics | Why compare E with D and D with C? | Prespecified estimands and matched controls |
| Q23 | Experimental design | 4 | Statistics | Why include an adaptive randomized prior? | Control for tuning flexibility and equal budgets |
| Q24 | Experimental design | 3 | Statistics | How will paired seeds and partitions improve comparisons? | Split and seed protocol, paired estimates |
| Q25 | Architecture search | 3 | Machine learning | How is retention measured when edge swaps preserve degrees? | Realized overlap calculation, valid graph checks |
| Q26 | Architecture search | 4 | Machine learning | How will infeasible retention bins and failed proposals be reported? | Bounded sampler, attempt logs and failure accounting |
| Q27 | Architecture search | 5 | Machine learning | Could adaptive allocation overfit inner validation scores? | Nested design, fixed budgets, untouched evaluation and sensitivity analysis |
| Q28 | Architecture search | 2 | Machine learning | What does a masked layer enforce during training? | Effective-weight and gradient tests, checkpoint checks |
| Q29 | Biological interpretation | 5 | Biology | What would make a neural architecture biologically meaningful? | Operational definition, curated prior provenance, validation boundaries |
| Q30 | Biological interpretation | 4 | Biology | Does pathway membership imply regulatory direction or causality? | Clear distinction, source annotation and restrained claims |
| Q31 | Biological interpretation | 3 | Biology | How will ambiguous or unmapped genes be handled? | Versioned mapping and exclusion accounting |
| Q32 | Biological interpretation | 5 | Biology | Could a stable predictive structure still have a misleading biological interpretation? | Stability analysis, alternative explanations, external evidence |
| Q33 | Statistical validity | 5 | Statistics | How could a significant result be practically unimportant? | Effect size, uncertainty, calibration and context |
| Q34 | Statistical validity | 4 | Statistics | How will multiple seeds, folds and metrics affect interpretation? | Prespecified primary metric and transparent uncertainty |
| Q35 | Statistical validity | 3 | Statistics | When can accuracy mislead in an imbalanced outcome? | Class balance, suitable metrics and prevalence baseline |
| Q36 | Statistical validity | 5 | Statistics | What confounding or selection effect could explain an apparent advantage? | Cohort, site and sampling analyses with limits |
| Q37 | Reproducibility | 3 | Engineering | Which artifacts are required to reproduce a comparison? | Code revision, environment, seeds, manifests and logs |
| Q38 | Reproducibility | 4 | Engineering | How would you detect a result produced by an accidental test-set leak? | Access boundary, audit trail and leakage regression tests |
| Q39 | Reproducibility | 2 | Engineering | Which compute and memory costs should accompany predictive scores? | Resource ledger and measurement method |
| Q40 | Reproducibility | 5 | Engineering | Why might zeroing forbidden weights fail to reduce runtime? | Implementation behavior and measured latency vs active connections |
| Q41 | Limitations | 4 | Research methods | What can five separate disease models support, and what can they not support? | Study-specific design and no unsupported cross-disease inference |
| Q42 | Limitations | 3 | Research methods | How should a null result be reported? | Prespecified comparisons, uncertainty and limitations |
| Q43 | Limitations | 5 | Research methods | Which conclusion would be least defensible even if E wins? | Claim boundaries and alternative explanations |
| Q44 | Ethics and governance | 4 | Governance | What approvals or access conditions apply before any cohort work? | Applicable authority records and data-rights evidence |
| Q45 | Ethics and governance | 5 | Governance | What would you do if a useful analysis conflicts with an access restriction? | Stop, preserve evidence and route through formal authority |
| Q46 | Generalization | 4 | Machine learning | How will site or cohort shift affect the meaning of generalization? | External validation plan and explicit target population |
| Q47 | Generalization | 5 | Statistics | What evidence would justify claims beyond the evaluated cohorts? | Independent data, prespecified design and uncertainty |
| Q48 | Future research | 3 | Research methods | Which optional extension should wait until the core framework is tested? | Dependencies, scope and evidence priorities |
| Q49 | Future research | 4 | Machine learning | What evidence would justify increasing model complexity? | Baseline comparison, added value and resource cost |
| Q50 | Doctoral contribution | 5 | Scholarship | What constitutes a successful doctorate independently of a particular performance result? | Original defensible contribution, rigorous methods and institutional criteria confirmed by authorities |
