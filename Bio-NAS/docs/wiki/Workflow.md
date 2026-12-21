# Workflow

This page describes the **one-way sync loop** from the master plan to GitHub tracking and published Pages artifacts.

## Source of truth

Edit the master plan first. Run the parser tests and regenerate both HTML pages with the [setup guide](https://github.com/AdamCankaya/PhDNeural/blob/main/Bio-NAS/GITHUB_PROJECTS_BIO-NAS_SETUP.md). Review the tracked public issue map. The 24 issue markers identify tasks across six semesters. Changing the task summary, date or placement can change its marker. Preview any sync and check existing issue history before making live changes.

## Configuration

```powershell
Copy-Item bio-nas_github_sync.config.json.example bio-nas_github_sync.config.json
```

| Setting | Example |
|---------|---------|
| `GITHUB_OWNER` | `AdamCankaya` |
| `GITHUB_REPO` | `PhDNeural` |
| `GITHUB_PROJECT_NUMBER` | `2` |
| `GITHUB_PROJECT_SCOPE` | `user` |

Authenticate via `gh auth login` (recommended) or `GITHUB_TOKEN` env var.

## Preview and dry run

```powershell
..\.venv\Scripts\python.exe scripts/sync_phd_to_github.py --dry-run --verify-remote
..\.venv\Scripts\python.exe scripts/publish_wiki.py --dry-run
```

## Wiki publish workflow

Wiki pages in `docs/wiki/` auto-publish on push to `main` when `Bio-NAS/docs/wiki/**` changes. Manual publish:

```powershell
..\.venv\Scripts\python.exe scripts/publish_wiki.py --dry-run
..\.venv\Scripts\python.exe scripts/publish_wiki.py
```

## Related pages

- [Roadmap and Tracking](Roadmap-and-Tracking)
- [FAQ and Troubleshooting](FAQ-and-Troubleshooting)
- [Home](Home)
