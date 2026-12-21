## Project environment and verification

- Run commands from the repository root with the project interpreter `.venv\Scripts\python.exe`. Shell activation does not persist across commands. Set `$env:PYTHONIOENCODING="utf-8"` before Python one-liners.
- Install test dependencies from `BASIL/docker/requirements.txt` plus pytest. The top-level project tooling requirements alone do not include the ML stack.
- Run the suite with `.venv\Scripts\python.exe -m pytest -q --tb=short --maxfail=3`.
- For a targeted test use `.venv\Scripts\python.exe -m pytest -q --tb=short --maxfail=3 BASIL/tests/test_phd_parser.py`.
- Check syntax with `.venv\Scripts\python.exe -m compileall -q BASIL/src BASIL/scripts BASIL/tests`. If installed, run `.venv\Scripts\python.exe -m ruff check BASIL/src BASIL/scripts BASIL/tests`.
- After roadmap edits run `.venv\Scripts\python.exe BASIL/scripts/embed_dashboard_plan.py`. Verify both generated pages and the published task-to-issue mapping. Publishing to GitHub is a separate operation.

## Project layout and parallel track boundaries

- Assign disjoint files across data acquisition and validation, models and search, evaluation and tests, and documentation. Keep shared configuration, entry points, master plan and final integration under one owner.
- Preserve raw datasets, historical caches, access-controlled data, credentials and `.env` files unless explicitly instructed. Keep sensitive records out of documentation, logs and commits.
- Separate smoke fixtures and demonstration metrics from research results. Split patients before fitting preprocessing or selecting models. Treat future follow-up and endpoint components as ineligible baseline inputs.
- Use `BASIL/phd_basil_master_plan.md` and `BASIL/docs/plans/ROADMAP.md` for current work. Archived proposals are historical.

## Local process policy

- Run local work in the foreground, a session-managed background task or a subagent. Keep it attached to the session.
- Never schedule local work through Windows automation or a local scheduled agent. Avoid Task Scheduler, detached PowerShell jobs and hidden background launchers.
- Use GitHub Actions for unattended work. Use an approved self-hosted runner when required. If the necessary runner is unavailable, report the blocker instead of creating a local schedule or detached process.
