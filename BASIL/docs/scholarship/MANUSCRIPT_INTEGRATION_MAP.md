# Manuscript integration map

Proposed writing is staged in `BASIL/docs/scholarship/`. Existing canonical manuscripts remain authoritative until the investigator assigns integration ownership. Do not copy provisional text into publication files without review of citations, endpoints, methods and current implementation status.

| Canonical material | Proposed destination | Integration action | Evidence gate |
| --- | --- | --- | --- |
| `BASIL/docs/dissertation/DISSERTATION_DRAFT.md` | `dissertation/CHAPTER_PROPOSALS.md` | Map the [proposal](dissertation/CHAPTER_PROPOSALS.md) by chapter number. Preserve the nine-chapter structure, keeping eligibility in 3, graph controls in 4, adaptation in 5, replication in 6 and interpretation in 7–9. | Confirm scope against master plan, endpoint cards and Agent 5 review. Verify every citation key. |
| `BASIL/papers/PAPER_1_BRCA.md` | [Paper 1 proposal](paper_1/MANUSCRIPT_PROPOSAL.md) | Retain the retrospective TCGA-BRCA benchmark question. Add abstract framework, rationale, controlled baseline methods, integrity safeguards, limitations and empty results/discussion tables. State that baseline benchmarking does not test the dissertation's future adaptive contribution. | Endpoint and assay audit, approved cohort and feature contracts, completed eligible runs, paired estimates, uncertainty, and sealed-test release decision. No prospective prediction or clinical utility claim. |
| `BASIL/papers/PAPER_1_REFERENCES.bib` | `references.bib` in scholarship root | Reconcile existing records with verified keys; preserve canonical bibliography until ownership is assigned. | DOI/identifier identity and source-level claim verification. |
| `BASIL/docs/papers/BRCA_TCGA_NAS_vs_BASIL_IEEE_Outline.docx` and duplicate under `BASIL/papers/` | Paper 1 revision proposal | Treat as outline input, not a source of results. Both outlines have the same Git blob at fb43ec0. Choose one maintainer before revision. | Compare both copies and confirm intended manuscript owner. |
| `BASIL/docs/presentations/BASIL_Thesis_Committee_Intro.pptx` and `_Short.pptx` | [Supervisor briefing](supervisor/BRIEFING.md), long slides 5–7 and 9, short slides 3–4 and 6 | Align motivation and proposed contributions with current five-track plan; check the dates and scope again before use. | Check dates, claims, endpoints and result status against current contracts. |
| `BASIL/docs/plans/archive/23-issue-376-finalize-dissertation.md` | Historical only | Consult for provenance; do not restore archived scope or deadlines without explicit current-plan support. | Current master plan takes precedence. |
| `BASIL/phd_basil_master_plan.md`, `docs/plans/ROADMAP.md`, `RESEARCH_INTEGRITY.md`, `COMPLETION_CRITERIA.md`, `RESEARCH_PREVIEW_2027-04-30.md` | Canonical constraints for all proposals | Reconcile claims and planned methods to current five-study objective, A–E comparisons, BRCA preview boundary, leakage controls and P0 gate. | Recheck at each manuscript revision. |

## Paper 1 structure proposal

1. Abstract: objective and design now; insert sample, endpoint, estimates and conclusion only after approved analysis.
2. Introduction: rationale for testing pathway structure against matched sparsity; define retrospective benchmark scope.
3. Related work: pathway-informed models, randomized sparse controls, conventional baselines and leakage-aware evaluation. Avoid claiming first use of biological priors.
4. Dataset and endpoint: TCGA-BRCA provenance, inclusion flow, chosen assay and endpoint card; distinguish archived expression availability from unverified pre-staging availability.
5. Methods: patient grouping, train-only preprocessing, elastic net and fixed MLP baseline; include further architectures only when implemented and approved. Define folds, paired metrics, uncertainty, calibration and resource recording.
6. Integrity and reproducibility: lineage, feature allowlist, split controls, environment and permitted aggregate release.
7. Results: cohort flow, class balance, paired development results and uncertainty placeholders; independent test results only if explicitly authorized and opened under protocol.
8. Discussion: interpret only observed retrospective estimates, distinguish benchmark findings from adaptive NAS, report limitations and null outcomes.

## Review checklist before integration

- Confirm current endpoint, assay, split, fold, metric and test-access contracts with Agents 1–5 and investigator.
- Replace provisional keys only after citation verification. Confirm exact claim support, publication status and access depth.
- Keep proposed, implemented, synthetic verification, approved experiment and observed result statements distinct.
- Check cross-document claims against master plan and P0. Record unresolved disagreements rather than silently resolving scientific decisions.
- Preserve data rights and embargoed or controlled information. Publish only approved traceable aggregates.
