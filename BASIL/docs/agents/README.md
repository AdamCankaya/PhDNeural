# BASIL agent continuity

## Start here

Review the [merged seven-role machine registry](https://github.com/AdamCankaya/PhDNeural/blob/8b5f3c2c862678b3613a3cd234cbcac0c9510142/BASIL/docs/agents/agent_registry.json) and [investigator guide](https://github.com/AdamCankaya/PhDNeural/blob/8b5f3c2c862678b3613a3cd234cbcac0c9510142/BASIL/docs/agents/INVESTIGATOR_GUIDE.md) alongside the adopted manual register. The merged snapshot covers 22 paths, including the 07 bootstrap charter. The investigator confirmed 07 registration separately. Recheck the current operational handoff before any replacement. Reconcile all 22 with the ownership table at seven-role adoption before operational use. Do not treat a proposal as current authorization.

Read the [seven-role dispatch checklist](DISPATCH_ADOPTION.md) before assuming a workspace. Automatic dispatch remains disabled. Use the role-specific ACK route and preserve every local writer until an explicit transfer.

Use the [registry](AGENT_REGISTRY.md) to find your charter, then read the handoff and decision history beside it. Follow the [startup and transfer protocol](AGENT_HANDOFF_PROTOCOL.md), [coordination rules](AGENT_COORDINATION_PROTOCOL.md) and [recovery runbook](RECOVERY_RUNBOOK.md). For a new conversation copy the [replacement prompt](templates/REPLACEMENT_PROMPT.md) with your ID. The [role template](templates/ROLE_TEMPLATE.md) defines the charter structure.

### Existing research branches

Agents 01–04 keep their current branches. From a clean, separate documentation workspace fetch the approved governance revision and inspect it with `git show <reviewed-sha>:BASIL/docs/agents/README.md`. Read linked documents at that same revision. Record its SHA and apply the rules manually on branches without them. No research merge is required.

Compare any earlier ROLE, HANDOFF, progress and decision files with the bootstrap records. Preserve local drafts and unique history. A reconciles its experiment handoff, B its engineering progress and drafts, C its published model records, and 04 both controls and independent replay workspaces. Before merging any PR touching the same paths coordinate resolution with 04 and the role owner. Never select one side wholesale. After governance adoption open a role-only continuity PR from main and identify the authoritative record to the team.

### Scientific review and scholarship

Look up 05 SCIENTIFIC_REVIEW and 06 SCHOLARSHIP in the [registry](AGENT_REGISTRY.md) before resuming. Read the [coordination routes](AGENT_COORDINATION_PROTOCOL.md) and current role PR as well as main. Historical pending charters may predate the latest registration. Confirm the investigator assignment, the accepted scope and the current writer before substantive work.

- 05 issues an independent assessment of the BRCA endpoint and design, bias, power and precision, including unresolved risks to dissertation claims.
- 06 prepares a reproducible search and source inventory, verifies references, and documents positioning, novelty and support for dissertation and Paper 1 claims.
- Keep role records on the permanent continuity branches. Agent 04 records reviewed registrations in a separate governance PR. Use a scoped review or writing PR for broader work with the investigator. No registration grants patient access or scientific or release approval.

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
