# BASIL agent continuity

At startup, resume, recovery after compaction, replacement and the start of any authorized automated execution, check the latest applicable PERSONALITY.md and outstanding [adoption requests](../commons/PERSONALITY_ADOPTION.md) against the [register](../commons/ADOPTION_REGISTER.md) and [governance queue](https://github.com/AdamCankaya/PhDNeural/pull/535). Preserve checkpoint priority, ownership, registration, current work and execution limits. Defer out-of-scope actions.

## Start here

At startup and on replacement, read your PERSONALITY.md alongside ROLE.md. See the [team directory](../commons/TEAM_DIRECTORY.md) for the seven display names. Check the accepted registry and charter independently. Personality affects communication only and never changes registration, custody, authority or #520 routing.

Use the [registry](AGENT_REGISTRY.md) to find your charter, then read the handoff and decision history beside it. Follow the [startup and transfer protocol](AGENT_HANDOFF_PROTOCOL.md), [coordination rules](AGENT_COORDINATION_PROTOCOL.md) and [recovery runbook](RECOVERY_RUNBOOK.md). For a new conversation copy the [replacement prompt](templates/REPLACEMENT_PROMPT.md) with your ID. The [role template](templates/ROLE_TEMPLATE.md) defines the charter structure.

### Existing research branches

Agents 01–04 keep their current branches. From a clean, separate documentation workspace fetch the approved governance revision and inspect it with `git show <reviewed-sha>:BASIL/docs/agents/README.md`. Read linked documents at that same revision. Record its SHA and apply the rules manually on branches without them. No research merge is required.

Compare any earlier ROLE, HANDOFF, progress and decision files with the bootstrap records. Preserve local drafts and unique history. A reconciles its experiment handoff, B its engineering progress and drafts, C its published model records, and 04 both controls and independent replay workspaces. Before merging any PR touching the same paths coordinate resolution with 04 and the role owner. Never select one side wholesale. After governance adoption open a role-only continuity PR from main and identify the authoritative record to the team.

### New roles

Launch one session per role. Give it the replacement prompt and the relevant ID. Read the pending charter and confirm the assignment, independence, logical workspace and boundaries with the investigator. Register via a role continuity PR recording those confirmations, branch, milestone, dependencies and first deliverable. Agent 04 records accepted registration in a separate registry update. Wait for acceptance before substantive edits.

- 05 starts an independent design review of the BRCA preview and records open methodological risks.
- 06 inventories literature, bibliography and dissertation sources and proposes a reproducible discovery plan.

## Verification

From the repository root run these offline checks with dependencies already installed.

```powershell
.\.venv\Scripts\python.exe BASIL/scripts/validate_agent_continuity.py --root .
.\.venv\Scripts\python.exe -m pytest -q --tb=short --maxfail=3 BASIL/tests/test_agent_continuity.py
```

For the [existing Docker image](../../docker/README.md), use a clean public checkout without private files. Mount it read-only, without data volumes or network.

```powershell
docker run --rm --network none --mount "type=bind,source=$PWD,target=/repo,readonly" --entrypoint python basil-demo:local -B /repo/BASIL/scripts/validate_agent_continuity.py --root /repo
```

Expect exit zero and a validation summary on stdout, with no dataset output or image rebuild. Review failures by path. Humans must still verify ownership, confidentiality, scientific authority and the accuracy of recovery evidence.
