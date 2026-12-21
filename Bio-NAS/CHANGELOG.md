# Changelog

All notable changes to the Bio-NAS project documentation and roadmap tooling are recorded here.

## 2026-12-20

- Replaced the former calendar with six semesters from Spring 2027 through Fall 2028. The 24 tasks include three paper submission targets and defense preparation.
- Made adaptive biological constraints central to five experimental tracks and independent disease studies. Parkinson's is provisional. Aging and longitudinal modeling are optional.
- Archived earlier issue plans and refreshed both HTML views. Previous entries below describe historical scope only.

## 2026-11-07

### Plan 2 closeout — dashboard disclaimer and Plan 3 handoff

- Empty `cohort_scope=discover` dashboard text now points at `exclusion_counts` (duplicate sample types without `days_to_collection`). It no longer says zero visit sequences mean one ranked sample remained.
- Status pages (blog, wiki, Plan 02, ROADMAP) record PR #489 as merged and name Plan 3 (#356) as next. The feature-map spec is not written in this change.

### Plan 2 BRCA match pairs — GDC discover scope

- `build_brca_longitudinal_matching.py --discover` pages open GDC `/cases` for TCGA-BRCA samples whose type is a YAML later type (Recurrent Tumor, Metastatic). No smoke manifest and no omic downloads. `summary.json` adds `cohort_scope` (`discover`, `smoke`, or `fixture`); `schema_version` stays 1.
- Docker Plan 2 defaults to `BRCA_MATCHING_SCOPE=discover`. `smoke` keeps the 8-case manifest. `SKIP_BRCA_MATCHING=1` unchanged. Zero match pairs on smoke remain expected.
- Dashboard Plan 2 disclaimer is scope-aware and lists `cohort_scope`.
- BRCA slice accepted for issue #355: documented join keys and exclusion rules. Discover returned 7 TCGA-BRCA cases and 0 match pairs (`ambiguous_duplicate_sample_type_without_time` on every case). Empty pairs meet the issue acceptance.

## 2026-11-02

### Timeline realignment (Summer 2026 → Spring 2029) + Active 3 cohort scope

- Restructured `phd_bio-nas_master_plan.md`: Summer 2026 kickoff, Fall 2026 Plans 1–2, Spring/Summer/Fall 2027–2028, Spring 2029 Plans 18–24; removed Winter quarter headers; executive dual-track table and **Active 3** (BRCA, RA, EA) vs deferred AD/T2D wording.
- Regenerated `phd_bio-nas_timeline_dashboard.html` and `phd_bio-nas_master_plan.html`; dashboard `STORAGE_KEY` → **`phd_plan_progress_v10`**; branding **PhD Roadmap 2026–2029**.
- Updated all 25 `docs/plans/*.md` quarter labels, ROADMAP, README, wiki, cohort inventory, and landing pages.
- After pull: run `python scripts/sync_phd_to_github.py --update-existing` to refresh GitHub issue titles/quarters (optional `--close-stale` only if checklist items change).

### Plan 1 complete — transition to Plan 2

- Unified Plan 1 Docker chain in `docker/entrypoint.sh`: BRCA download → GDC inventory verify → optional BRCA NAS → ADNI scaffold → RA (GSE71841) → T2D skip → EA (GSE87571) → static dashboard → optional repository dispatch.
- Marked Plan 01 docs, ROADMAP, wiki, and cohort inventory as **Complete** with deferred ADNI/KORA/process items; Plan 02 marked **Ready to start**.
- Timeline dashboard: `STORAGE_KEY` → `phd_plan_progress_v10` seeds Plan 1 checklist item complete for new visitors (supersedes v9 note below).
- Closed GitHub issue #354 with completion comment; blog post announces Plan 2 focus.

### Plan 2 BRCA longitudinal matching (#355)

- Added `docs/data/matching_strategy.md`, `src/config/longitudinal_keys.yaml`, `src/data/brca_longitudinal_matching.py`, and `scripts/build_brca_longitudinal_matching.py` (GDC metadata + `--fixture` offline mode).
- Docker: entrypoint step after inventory verify (`SKIP_BRCA_MATCHING` default off), `PyYAML` in image, `PYTHONPATH=/app`, artifacts under `data/tcga/BRCA/longitudinal_matching/`.
- Dashboard: pipeline steps table, Plan 2 section, **Longitudinal matching** column on TCGA-BRCA row.
- Tests: `test_brca_longitudinal_matching.py`, `test_longitudinal_keys.py`, `test_build_brca_matching_cli.py`, entrypoint contract + expanded `test_build_dashboard.py`.

### Plan 2 follow-up — drop unranked GDC sample types

- Unranked `sample_type` rows are dropped before visit ordering (`drop_unranked_sample_types`); fixes smoke cohort whole-case `missing_time_and_rank` exclusions when extra biospecimen types are listed.
- `summary.json` adds `n_samples_dropped_unranked` and `sample_types_observed`; dashboard Plan 1/Plan 2 section headings and updated Plan 2 disclaimer.

## 2026-10-20

### Roadmap calendar shift (Spring 2026 start)

- Cascaded all quarter labels one semester earlier in `phd_bio-nas_master_plan.md` (Spring 2026 → Summer 2029; no Fall 2026; Summer 2029 defense quarter unchanged).
- Merged former Spring 2029 synthesis tasks into Winter 2028; regenerated dashboard and master-plan HTML.
- Updated wiki, README, per-issue plans, and committee presentation builder. After push, run `python scripts/sync_phd_to_github.py --update-existing --close-stale --prune-project` with a token that has `read:project` / `project` scopes to refresh `phd-sync` issues and Project #2.

## 2026-07-26

### Docker-first deploy docs (Windows)

- Added **§ 5 Deploy with Docker (Windows)** to `README.md`: install Docker Desktop, start the engine, load `docker/Dockerfile`, build/run the image via Compose or `docker build` / `docker run`.
- Expanded `docker/README.md` with Windows Docker Desktop prerequisites and explicit Dockerfile → image steps.
- Updated root `PhD/README.md`, wiki Home / FAQ / Data Acquisition BRCA / Infrastructure Runbook / sidebar to point at the Docker Desktop workflow.

## 2026-07-24

### Dual-Track schedule in roadmap docs

- Annotated every quarter and all **24** checklist items in `phd_bio-nas_master_plan.md` with **Track scope** (A / B / Shared / A vs B) and **Cohort** (BRCA, Other 4, All 5).
- Documented the BRCA **scaling gate**: Year 3 Other 4 dual-track work is justified by a Track B advantage on BRCA holdout.
- Expanded README, wiki Home, and Roadmap tables with Track × cohort columns.
- Expanded [FAQ](docs/wiki/FAQ-and-Troubleshooting.md) (why Bio-NAS, why two tracks, why BRCA, why five diseases, when to scale).
- Expanded [Glossary](docs/wiki/Glossary.md) with Track A/B, MaskedLinear, KEGG/Reactome, comparative matrix, and related terms.

### Timeline ↔ GitHub issues (1:1)

- Expanded all **24** checklist items in `phd_bio-nas_master_plan.md` with nested **Deliverables / Acceptance / Dependencies** requirements.
- Enriched synced GitHub issue bodies (`label:phd-sync`) with Summary + Implementation requirements; issues **#354–#377**.
- Closed stale roadmap issues whose sync-ids no longer matched the plan (including prior **#303–#326**) and pruned Project #2.
- Timeline dashboard now shows requirement bullets and an **Open issue #N** link per item (`STORAGE_KEY` → `phd_plan_progress_v8`).
- Added generated `phd_bio-nas_master_plan.html` (issue-linked) for GitHub Pages at `/Bio-NAS/`.
- Aligned README, wiki, setup guide, and root portfolio links to `…/PhDNeural/Bio-NAS/…` URLs.
- Added `tests/test_phd_parser.py` covering nested requirements, issue body shape, and the 24-task live plan contract.
- Fixed parser so quarter **Goal** metadata is preserved under Step headings.
