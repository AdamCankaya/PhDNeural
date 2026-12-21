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

The 2027-28 plan maps #491-514 to task IDs in the tracked file `.bio-nas_open_issues.json`. Keep that public map aligned with any newly created task IDs and rerender both pages. Local sync state is private. Changing a summary or moving a task can change its ID. Review proposed new issues and retirements before syncing. The log of previous schedules remains in the [archive](docs/plans/archive/README.md).

### Manual GitHub Actions sync

The default dry run parses the plan offline. For a live dispatch, configure the repository variables GITHUB_OWNER, GITHUB_REPO and GITHUB_PROJECT_NUMBER as described in the wiki and use a dedicated `PHD_PROJECT_TOKEN` Actions secret with access to the target project and repository issues. The workflow uses this credential only for a live run. Never commit it. See [GitHub's guidance for automating Projects](https://docs.github.com/en/issues/planning-and-tracking-with-projects/automating-your-project/automating-projects-using-actions).

The live workflow exports only task IDs and public issue numbers in the `semester-issue-map` artifact. Review that mapping before refreshing the tracked file. Private project metadata stays on the runner.

Live surfaces:

- [Timeline dashboard](https://adamcankaya.github.io/PhDNeural/Bio-NAS/phd_bio-nas_timeline_dashboard.html)
- [Master plan HTML](https://adamcankaya.github.io/PhDNeural/Bio-NAS/phd_bio-nas_master_plan.html)
- [Pages landing](https://adamcankaya.github.io/PhDNeural/Bio-NAS/)

Project board: [PhD Master Plan (Project #2)](https://github.com/users/AdamCankaya/projects/2)
