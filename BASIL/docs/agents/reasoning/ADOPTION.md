# Sentinel handoff and adoption guide

**BASIL-ARP-001 v1.0.0 · proposed G2** affects seven roles and their verification workflow. No change to authorization, P0, custody, #520 routing, deployment or research. See the [policy and role matrix](../ADAPTIVE_REASONING_POLICY.md), [capability evidence](CAPABILITIES.md) and [governance protocol](../GOVERNANCE_CHANGE_PROTOCOL.md). The implementation PR and its numeric handoff carry the reviewed SHA, checks, findings and any outstanding limitations.

## Integration owner and sequence

1. **04 Sentinel** is requested to maintain this policy, distribute approved revisions, track roles and arrange independent verification. [Coordination request](https://github.com/AdamCankaya/PhDNeural/pull/535#issuecomment-7946129349) and [04's response](https://github.com/AdamCankaya/PhDNeural/pull/535#issuecomment-7946321553) reserve shared writes. The isolated proposal does not grant a lease. Review [the proposed shared edits](sentinel-integration.patch) against base `30cd37443b58d1d5abb86eb2a3080ea2c175ad7b`. Check current head, active writers and #548. Record sole writer, reviewed base, scope, duration and release before integration. Reconcile overlapping changes hunk by hunk.
2. After scope confirmation, from the authorized clean checkout run `git apply --check BASIL/docs/agents/reasoning/sentinel-integration.patch`. Inspect all ten targets. Only the confirmed writer should then use `git apply` with that same file. If context changed, manually port the short insertions and recheck links. Keep owner files, evidence and unrelated changes intact. Review the resulting diff, repeat the checks below and obtain independent review of the exact integrated revision. Retire the patch once integrated.
3. Obtain explicit investigator disposition on the G2 policy and approved revision. Follow protected-branch review and merge requirements. The temporary implementer cannot approve, merge, record other owners' receipts or release workspaces. No new model entitlement, dispatch commissioning or research decision is requested.
4. On confirmed approval, 04 assigns the next unique GOV ID. Record exact authoritative revision, predecessor, scope, approval evidence, dependencies and impact in the [changelog](../GOVERNANCE_CHANGELOG.md) and [adoption ledger](../governance_adoption.json). Render the [register](../GOVERNANCE_ADOPTION_REGISTER.md) through the existing governance tooling. Publish one sanitized request on the governance PR with a numeric parent reply. Keep #520 for scoped BRCA preview communications by existing senders only.
5. Check each response against the request ID, version and authoritative SHA. Obtain a role-owned implementation commit, checks and independent evidence for each row. Follow the trusted receipt process including an independent peer for 04 and separate authority verification. Record pending or blocked roles honestly. Recheck after model, client, instruction or policy changes. No receipt by proxy, inferred adoption or automatic enrollment.

## One instruction for all seven owners

> At your next authorized start or resumption, recover your identity, workspaces, previous custody and approved revision. Read AGENTS.md and BASIL/docs/agents/ADAPTIVE_REASONING_POLICY.md at that SHA. Compare your role row and host against the capability evidence. Apply intake classification, escalation, mandatory checks and fallback C wherever selection is unverified. In your own continuity PR link the canonical policy from ROLE.md, note the reviewed revision, actual limitations, checks, blockers and next step in HANDOFF.md and append a dated decision to DECISIONS.md. Preserve earlier decisions and all independent review. Reply on the governance request with your numeric role, GOV ID, version, exact SHA, evidence and ACK or BLOCKER using the existing template and numeric REPLY_TO. Do not claim unobserved settings.

Use the [ACK template](../templates/GOVERNANCE_ACK_TEMPLATE.md). The following checklist specifies what each owner demonstrates in addition to that instruction. All seven await approval and individual evidence. Record live status only in the existing register.

| Owner | Owner-specific check |
| --- | --- |
| 01 Atlas | Classify source inventory and escalate endpoint interpretation. |
| 02 Ada | Distinguish ordinary validation from a leakage discovery. |
| 03 Max | Distinguish standard debugging from novel architecture assessment. |
| 04 Sentinel | Retain two mandatory auditors and independent acceptance for combined P0 review. |
| 05 Sage | Confirm the Extra High recommendation and the fallback for statistical power work. |
| 06 Athena | Escalate synthesis when published findings conflict. |
| 07 Clara | Escalate institutional interpretation and preserve human decision authority on the governance channel. |

## Investigator setup and troubleshooting

No settings change or IDE restart is required for the document workflow. Running agents must read the approved revision and reply individually. No automatic change to current sessions. Where the client offers presets, optionally choose GPT-6.3 Astra and High for 01–04, 06 and 07 or Extra High for 05. Leave an unsupported choice unchanged. Record displayed preferences as configured only. Open a fresh session with proper custody if verifying persistence, compare the displayed selection, inspect allowed worker types and record any effective metadata the host actually supplies. If a branch lacks the policy, use the approved commit with `git show <SHA>:BASIL/docs/agents/ADAPTIVE_REASONING_POLICY.md` and follow its linked documents at that revision. If recovery or scope is uncertain follow the [runbook](../RECOVERY_RUNBOOK.md).

The five TOML files under [templates](templates/) have no effect in this location. Routine and engineering work map to routine_worker and engineering_worker. Consequential technical, scientific and integrity reviews map respectively to critical_reviewer, scientific_reviewer and integrity_auditor. Do not activate by default. For a later approved pilot verify client support in a trusted, disposable fixture, place reviewed standalone files under the fixture's `.codex/agents/`, start fresh and verify discovery, effective settings and enforced restrictions separately. A reviewer needs independent read-only enforcement. If unavailable, keep templates inactive. Never replace the fixed roles or copy a template over an existing definition.

## Offline verification

The helper rejects requests to waive review regardless of how a task was labeled. It cannot enforce a review outside its own call. Owners must verify actual worker assignments, test results and independent receipts separately. For general technical work use `technical-judgment`. Pass all relevant risk tags, including any sensitive boundary. An unknown tag requires classification against the policy before retrying. The effort flags accept `xhigh` or quoted `"extra high"` for the top tier.

Run from the repository root using the project environment. Supply the full trusted base SHA to governance checks. Example task tags are explicit policy inputs. Omit the parent parameter if unknown. Use `--help` for unresolved prior effort, changed boundaries, worker and request fields. The helper cannot launch a child, alter settings, authorize work or waive review.

```powershell
.\.venv\Scripts\python.exe BASIL/scripts/reasoning_policy.py pr-status endpoint --parent-effort medium --worker audit_worker
.\.venv\Scripts\python.exe BASIL/scripts/validate_reasoning_profiles.py
.\.venv\Scripts\python.exe BASIL/scripts/validate_agent_continuity.py --root .
.\.venv\Scripts\python.exe BASIL/scripts/validate_governance.py --root . --base 30cd37443b58d1d5abb86eb2a3080ea2c175ad7b
.\.venv\Scripts\python.exe -m compileall -q BASIL/src BASIL/scripts BASIL/tests
.\.venv\Scripts\python.exe -m ruff check BASIL/src BASIL/scripts BASIL/tests
.\.venv\Scripts\python.exe -m pytest -q --tb=short --maxfail=3
```

Expect Extra High with an unverified effective setting in the example. Profile checks validate a narrow documented TOML subset and safety clauses. They cannot attest to semantics, runtime discovery or permissions. A passing governance dry run can still show pending human actions. Follow the audit and retest requirements in [AGENTS.md](../../../../AGENTS.md).

## Recovery and rollback

Before integration, withhold the proposal or the patch. After integration, pause reliance on any suspect routing, preserve custody and evidence and use the prior approved workflow with full mandatory checks. Notify 04 and the investigator. In a reviewed reversal PR revert only the applicable policy and integration commits, reconciling later shared edits individually. Retain historical decisions and receipts, record supersession through governance, rerun checks and notify each owner to confirm the restored revision. No user config, service or IDE rollback is required by this proposal.
