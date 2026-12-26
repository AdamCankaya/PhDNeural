# BASIL synthetic smoke runtime

Run `docker compose -f BASIL/docker-compose.yml run --rm --build synthetic` from the repository root.
The image has no downloader, model trainer, patient mount, network or publication path.
It generates its own deterministic software fixture, writes only to a disposable tmpfs,
and prints a development-only warning. No clinical or research evidence is produced.

Do not add volumes, override the entry point or pass external files or credentials.
The former Plan-1 scripts refuse execution, including the former dashboard.
Acquisition and audit work stays outside this service.

There is deliberately no deployable research service. Research storage, approved
identities and independent access review are outstanding. The local preflight
`.venv\Scripts\python.exe BASIL/scripts/run_integrity.py research` emits sanitized JSON
and exits 2. It cannot reserve participants, fit a model or issue approvals.
See [P0 verification](../verification/README.md) for the independent checks.
