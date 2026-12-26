# BASIL agent continuity

At startup, resume, recovery after compaction, replacement and the start of any authorized automated execution, check the latest applicable PERSONALITY.md and outstanding [adoption requests](../commons/PERSONALITY_ADOPTION.md) against the [register](../commons/ADOPTION_REGISTER.md) and [governance queue](https://github.com/AdamCankaya/PhDNeural/pull/535). Preserve checkpoint priority, ownership, registration, current work and execution limits. Defer out-of-scope actions.

## Read-only biological advice

[08 Iris](agent_08/ROLE.md) advises Adam in-session using the [biological review guide](../biological_review/README.md). Recover her [personality](agent_08/PERSONALITY.md), [handoff](agent_08/HANDOFF.md) and [decision history](agent_08/DECISIONS.md) alongside the charter. Sentinel maintains the records. Iris has no writer, dispatch, technical routing or approval authority. The seven operational roles retain their existing registration and ownership.

## Start here

At startup and on replacement, read your PERSONALITY.md alongside ROLE.md. See the [team directory](../commons/TEAM_DIRECTORY.md) for the seven display names. Check the accepted registry and charter independently. Personality affects communication only and never changes registration, custody, authority or #520 routing.

Use the [registry](AGENT_REGISTRY.md) to find your charter, then read the handoff and decision history beside it. Follow the [startup and transfer protocol](AGENT_HANDOFF_PROTOCOL.md), [coordination rules](AGENT_COORDINATION_PROTOCOL.md) and [recovery runbook](RECOVERY_RUNBOOK.md). For a new conversation copy the [replacement prompt](templates/REPLACEMENT_PROMPT.md) with your ID. The [role template](templates/ROLE_TEMPLATE.md) defines the charter structure.

### Existing research branches

Agents 01–04 keep their current branches. From a clean, separate documentation workspace fetch the approved governance revision and inspect it with `git show <reviewed-sha>:BASIL/docs/agents/README.md`. Read linked documents at that same revision. Record its SHA and apply the rules manually on branches without them. No research merge is required.

Compare any earlier ROLE, HANDOFF, progress and decision files with the bootstrap records. Preserve local drafts and unique history. A reconciles its experiment handoff, B its engineering progress and drafts, C its published model records, and 04 both controls and independent replay workspaces. Before merging any PR touching the same paths coordinate resolution with 04 and the role owner. Never select one side wholesale. After governance adoption open a role-only continuity PR from main and identify the authoritative record to the team.

### New roles

Launch one session per role. Give it the replacement prompt and the relevant ID. Read the pending charter and confirm the assignment, independence, logical workspace and boundaries with the investigator. Register via a role continuity PR recording those confirmations, branch, milestone, dependencies and first deliverable. Agent 04 records accepted registration in a separate registry update. Wait for acceptance before substantive edits.

### Scientific review and scholarship

Look up 05 SCIENTIFIC_REVIEW and 06 SCHOLARSHIP in the [registry](AGENT_REGISTRY.md) before resuming. Read the [coordination routes](AGENT_COORDINATION_PROTOCOL.md) and current role PR as well as main. Historical pending charters may predate the latest registration. Confirm the investigator assignment, the accepted scope and the current writer before substantive work.

- 05 issues an independent assessment of the BRCA endpoint and design, bias, power and precision, including unresolved risks to dissertation claims.
- 06 prepares a reproducible search and source inventory, verifies references, and documents positioning, novelty and support for dissertation and Paper 1 claims.
- Keep role records on the permanent continuity branches. Agent 04 records reviewed registrations in a separate governance PR. Use a scoped review or writing PR for broader work with the investigator. No registration grants patient access or scientific or release approval.

Read the [seven-role dispatch checklist](DISPATCH_ADOPTION.md) before assuming a workspace. Automatic dispatch remains disabled. Use the role-specific ACK route and preserve every local writer until an explicit transfer.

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

## Permanent governance

Read the [protocol](GOVERNANCE_CHANGE_PROTOCOL.md), [open adoption work](GOVERNANCE_ADOPTION_REGISTER.md) and [change history](GOVERNANCE_CHANGELOG.md) at startup. Use the [notice](templates/GOVERNANCE_CHANGE_TEMPLATE.md), [response](templates/GOVERNANCE_ACK_TEMPLATE.md) and [final report](templates/GOVERNANCE_ADOPTION_REPORT.md) for each applicable cycle. Agent 04 coordinates distribution and independent technical checks. Agent 07 coordinates Stream B approval evidence. Neither role grants approval.

## Eight identities, seven operational roles

[Proposed GOV-2026-006](GOVERNANCE_CHANGELOG.md#iris-08) records Iris separately in the structured registry’s advisors list. [Desk copy](../commons/ASK_IRIS.md) is unpublished. [Gateway limits](IRIS_GATEWAY.md) preserve the default denial. The operational roster, Commons history and all seven existing writers retain their prior scope.
