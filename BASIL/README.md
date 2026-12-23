# BASIL · Adaptive biological constraints for disease prediction

[Semester timeline](phd_basil_timeline_dashboard.html) · [Live timeline](https://adamcankaya.github.io/PhDNeural/BASIL/phd_basil_timeline_dashboard.html) · [Master plan](phd_basil_master_plan.md) · [Roadmap](docs/plans/ROADMAP.md) · [Dissertation](docs/dissertation/DISSERTATION_DRAFT.md)

See [BASIL agent governance](docs/agents/README.md), the [investigator guide](docs/agents/INVESTIGATOR_GUIDE.md) and [dispatch and recovery status](docs/agents/DISPATCH_AND_RECOVERY.md) for current operational coordination.

## 1. Research question

Does learning how much pathway connectivity to retain improve predictive generalization over a fixed biological architecture under matched search budgets? Which gains can be explained by sparsity alone?

| Track | Method | Role |
|---|---|---|
| A | Classical models | Check the value of neural search |
| B | Unconstrained dense NAS | Standard search reference |
| C | Degree-matched random sparse NAS | Isolate sparsity |
| D | Hard biological NAS | Test the information in curated connectivity |
| E | Adaptive biological NAS | Learn prior retention under a bounded search |

The [algorithm plan](docs/plans/ADAPTIVE_SEARCH.md) defines the proposed contribution and controls. The existing toy width searches do not implement this study.

## 2. Schedule and publications

| Semester | Goal | Deliverable |
|---|---|---|
| Spring 2027 | Establish valid prediction tasks | Five cohort cards, protocol and working BRCA baseline |
| Summer 2027 | Separate pathway knowledge from sparsity | BRCA A–D benchmark and Paper 1 draft |
| Fall 2027 | Develop adaptive search and replicate | Track E, second disease and Paper 1 submission by 15 Nov |
| Spring 2028 | Scale the frozen protocol | Five independent models targeted and Paper 2 submission by 15 Apr |
| Summer 2028 | Evaluate unseen participants | Results, uncertainty and Paper 3 submission by 15 Aug |
| Fall 2028 | Defend and release | Defense target 15 Nov and deposit target 10 Dec |

These are planning dates. [Completion criteria](docs/plans/COMPLETION_CRITERIA.md) require written committee approval for a reduction to two or three studies. Null findings remain reportable.

## 3. Data and readiness

The [shared framework decision](docs/plans/SHARED_FRAMEWORK.md) covers breast cancer, rheumatoid arthritis, Alzheimer’s disease, type 2 diabetes and provisional Parkinson’s disease. Train each independently. See the [cohort inventory](docs/data/cohort_inventory.md) for access and eligibility. Start with a static assay and a defined endpoint. Additional modalities, temporal models, multitask severity heads and distributed computing are optional.

Docker currently exercises small BRCA, RA and auxiliary epigenetic aging samples. ADNI and KORA are access-dependent. Parkinson’s is a proposed study. The 2026 BRCA discovery run found no usable longitudinal pairs in seven candidate cases. [Research integrity work](docs/plans/RESEARCH_INTEGRITY.md) must precede clinical comparisons.

## 4. Roadmap tools

The Markdown master plan defines 24 tasks. [GitHub setup](GITHUB_PROJECTS_BASIL_SETUP.md) covers issue synchronization. Regenerate both HTML views from the repository root after edits.

```powershell
.\.venv\Scripts\python.exe BASIL/scripts/embed_dashboard_plan.py
.\.venv\Scripts\python.exe -m pytest -q --tb=short --maxfail=3
```

[Wiki source](docs/wiki/Home.md) · [Paper materials](papers/README.md) · [Changelog](CHANGELOG.md)

## 5. Deploy with Docker (Windows)

BASIL is meant to run **inside Docker**. On Windows, install and start **Docker Desktop**, then build the image from [`docker/Dockerfile`](docker/Dockerfile) and run it (Compose is the recommended path).

### Step 1 — Install Docker Desktop

1. Download **Docker Desktop for Windows** from [https://docs.docker.com/desktop/setup/install/windows-install/](https://docs.docker.com/desktop/setup/install/windows-install/).
2. Run the installer. Enable the **WSL 2** backend when prompted (recommended).
3. Finish setup and **reboot** if the installer asks you to.
4. Launch **Docker Desktop** from the Start menu and wait until the engine shows **Running** (whale icon steady in the system tray).
5. Confirm in PowerShell or Windows Terminal:

```powershell
docker version
docker compose version
```

Both commands should print client/server (or Compose) version info without connection errors.

### Step 2 — Clone the repository

```powershell
git clone https://github.com/AdamCankaya/PhDNeural.git
cd PhDNeural\BASIL
```

Compose and the Dockerfile live under **`BASIL/`** (not the parent `PhDNeural/` / `PhD/` root).

### Step 3 — Load the Dockerfile and build the image

The image is defined by [`docker/Dockerfile`](docker/Dockerfile). Compose wires that file via [`docker-compose.yml`](docker-compose.yml).

**Recommended (Compose — builds from the Dockerfile automatically):**

```powershell
cd PhDNeural\BASIL   # if you are not already here
docker compose up --build
```

**Manual equivalent (build the Dockerfile, then run the image):**

```powershell
cd PhDNeural\BASIL
docker build -f docker\Dockerfile -t basil-demo:local .
docker run --rm -v "${PWD}/data/tcga:/data/tcga" -v "${PWD}/data/adni:/data/adni" basil-demo:local
```

From a parent checkout that contains `BASIL/`:

```powershell
docker compose -f BASIL/docker-compose.yml up --build
```

### Step 4 — What the container does

On first run, the entrypoint (`docker/entrypoint.sh`):

1. Downloads a tiny **open-access** TCGA-BRCA sample from the GDC API (~5–10 joint meth+RNA cases + clinical; no login / token).
2. Writes data under `BASIL\data\tcga\BRCA` and verifies inventory via the public GDC API → `data\tcga\inventory_verification\`.
3. **Optional legacy check** builds BRCA longitudinal matching artifacts from an open GDC metadata discover query (default `BRCA_MATCHING_SCOPE=discover`; `smoke` keeps the 8-case manifest) → `data\tcga\BRCA\longitudinal_matching\` (`SKIP_BRCA_MATCHING=1` to skip).
4. Runs optional CPU toy NAS for **BRCA**, then the **ADNI scaffold** under `data\adni\` (status JSON while DUA pending).
5. Downloads and verifies public **RA** (GSE71841) and **Epigenetic Aging** (GSE87571) GEO smokes; runs optional toy NAS per disease; **skips T2D/KORA** by default.
6. Builds the static dashboard at `BASIL\data\dashboard\dashboard.html` (pipeline steps, optional matching summary, BRCA + RA + EA rows when successful).

Re-runs skip downloads when each disease `.ready` marker already exists.

### Step 5 — View results on Windows

| Location | Path |
|----------|------|
| **Toy NAS dashboard** | `BASIL\data\dashboard\dashboard.html` (always regenerated; lists failed steps if any) |
| Host (Explorer) BRCA | `BASIL\data\tcga\BRCA\`, `BASIL\data\tcga\inventory_verification\`, `BASIL\data\tcga\BRCA\longitudinal_matching\` |
| Host (Explorer) RA / EA | `BASIL\data\ra\`, `BASIL\data\epigenetic_aging\` |
| Host (Explorer) ADNI | `BASIL\data\adni\` (`adni_access_status.json` while DUA pending) |
| Key files | `nas_demo_results.json`, `manifest.json`, `demographics.json`, `files\`, `verification.json`, `adni_access_status.json` |
| Logs | Dozzle UI at [http://localhost:8080](http://localhost:8080), or `docker compose logs basil-demo` |

Full contract, volumes, and troubleshooting: [`docker/README.md`](docker/README.md). Alzheimer's acquisition: [`docs/wiki/Data-Acquisition-Alzheimer's.md`](docs/wiki/Data-Acquisition-Alzheimer's.md).
### Notes

- Keep **Docker Desktop running** whenever you build or run containers.
- After changing `docker-compose.yml` or the Dockerfile, recreate with `docker compose up --build`.
- Host-only `pip install` is a fallback for development; see “Without Docker” in [`docker/README.md`](docker/README.md). Prefer the container for reproducible demos.

---

## License & citation

This repository documents an active PhD research program. Citation and licensing details will be added upon framework release.
