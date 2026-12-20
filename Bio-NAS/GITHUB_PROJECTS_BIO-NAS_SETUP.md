# GitHub Projects Setup

> **This guide has moved to the project wiki.**

For the full GitHub Projects v2 setup, sync workflow, semester roadmap tracking, and troubleshooting:

- **Wiki (published):** [Workflow](https://github.com/AdamCankaya/PhDNeural/wiki/Workflow)
- **Repo source (edit here):** [`docs/wiki/Workflow.md`](docs/wiki/Workflow.md)

Related wiki pages:

- [Roadmap and Tracking](https://github.com/AdamCankaya/PhDNeural/wiki/Roadmap-and-Tracking) — **24-task** six-semester calendar, issue format, labels
- [FAQ and Troubleshooting](https://github.com/AdamCankaya/PhDNeural/wiki/FAQ-and-Troubleshooting)

### Local verification

From the repository root, review the 24 parsed tasks and the proposed changes before updating live project data.

~~~powershell
.\.venv\Scripts\python.exe Bio-NAS/scripts/sync_phd_to_github.py --parse-only
.\.venv\Scripts\python.exe Bio-NAS/scripts/sync_phd_to_github.py --dry-run
.\.venv\Scripts\python.exe Bio-NAS/scripts/embed_dashboard_plan.py
.\.venv\Scripts\python.exe -m pytest -q --tb=short --maxfail=3
~~~

The 2027?28 plan maps #491?514 to task IDs in the tracked file `.bio-nas_open_issues.json`. Keep that public map aligned with any newly created task IDs and rerender both pages. Local sync state is private. Changing a summary or moving a task can change its ID. Review proposed new issues and retirements before syncing. The log of previous schedules remains in the [archive](docs/plans/archive/README.md).

Live surfaces:

- [Timeline dashboard](https://adamcankaya.github.io/PhDNeural/Bio-NAS/phd_bio-nas_timeline_dashboard.html)
- [Master plan HTML](https://adamcankaya.github.io/PhDNeural/Bio-NAS/phd_bio-nas_master_plan.html)
- [Pages landing](https://adamcankaya.github.io/PhDNeural/Bio-NAS/)

Project board: [PhD Master Plan (Project #2)](https://github.com/users/AdamCankaya/projects/2)
