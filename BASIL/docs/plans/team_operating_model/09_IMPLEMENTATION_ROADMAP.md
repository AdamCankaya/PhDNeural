# 09 — Implementation roadmap

**DRAFT — PROPOSED OPERATING MODEL — NOT YET ADOPTED**

## Delivery gates

Adam requested implementation and PR submission. This branch delivers an isolated package and desk exercise. [Current governance](../../agents/GOVERNANCE_CHANGE_PROTOCOL.md) remains in force. Transfer duties only on an approved effective revision with verified authority. Do not interrupt the [research preview](../RESEARCH_PREVIEW_2027-04-30.md).

| Phase and owner | Participants, output and dependency | Estimate and required access | Adam's decision and exit evidence | Risk and rollback |
|---|---|---|---|---|
| 0 Assessment · temporary architect | Independent readers compare main, active work and #520 | 4–8 h, read only | Review discrepancies and custody | Stale snapshot. Refresh before use |
| 1 Leadership · Sentinel | Clara and owners prepare G2 delegation after scope approval | 4–7 h, scoped documentation PR | Approve precise duties and exclusions. One accountable owner per activity | Dual ownership. Retain 04 until effective transfer |
| 2 Commons · Athena | Sage, Clara and Sentinel reconcile #569 and #574 separately | 4–7 h, docs only, separate permission for posts | Approve public copy and publisher. Verify destination | Noise. Preserve prior navigation, suspend new publication |
| 3 Model · Clara with Sentinel | Leads reconcile phases 1–2, charters and recovery | 6–10 h, governance PR | Approve bounded pilot scope and independent reviewer | Self-review. Replace conflicted reviewer |
| 4 Pilot · Sentinel | Domain leads and independent reviewer compare [desk cases](11_SUCCESS_MEASURES.md) with actual controls | 6–12 h, sanitized records only | Review findings, verify no custody or research changes | Interruption. End trial and preserve findings |
| 5 Adoption · Sentinel until cutover | Clara compiles evidence, affected owners respond, independent reviewer verifies | 8–16 h, scoped PRs and confirmed replies | Approve final text and effective dates. Verify applicable rows | False closure. Suspend delegation, formally restore prior ownership, retain restrictions and history |
| 6 Optimization · Clara | Athena assesses usefulness, Sentinel checks cost and independence | 3–6 h, metadata reads | Retain, revise or retire after comparing baseline and trial | Overhead. Remove optional reporting |

Phases 1 and 2 may run concurrently on disjoint files. Baseline observation may overlap both. The desk exercise precedes any live trial. A trial exercising new powers requires prior effective authority. Estimates total 31–58 combined focused hours after assessment, excluding queues and research. Existing CI and Gemini costs apply per reviewed revision. No additional recurring service, runner or model budget is assumed.

## Proposed PR sequence for authorized owners

Inspect live PR heads and custody before selecting files. Reuse overlapping proposals through their owners. Paths are relative to the repository root or named directory.

| Order | Owner and exact change | Verification |
|---|---|---|
| 1 | Temporary architect submits this isolated package | 13 indexed documents, links, identities, independent review |
| 2 | 04 reconciles [#574](https://github.com/AdamCankaya/PhDNeural/pull/574) with AGENTS.md and BASIL/docs/agents/{README.md,agent_registry.json,AGENT_REGISTRY.md,INVESTIGATOR_GUIDE.md,ORGANIZATIONAL_STRUCTURE.md,DISPATCH_ADOPTION.md} | Count seven execution roles separately from the advisor. Correct #536 status without enabling it. Test denied operations |
| 3 | 04 integrates Clara's G2 amendments in RESPONSIBILITY_MATRIX.md, COMMUNICATION_MATRIX.md, AGENT_COORDINATION_PROTOCOL.md and GOVERNANCE_CHANGE_PROTOCOL.md under BASIL/docs/agents | Reconcile #565, #573 and #575. Retain #520 sender restrictions |
| 4 | Athena prepares copy, authorized editor reconciles #569 in BASIL/docs/commons/{TEAM_DIRECTORY.md,DISCUSSION_CATEGORIES.md,INTERACTION_PROTOCOL.md,ACTIVITY_TEMPLATES.md,discussions.json} | Check URLs, AI attribution, alt text and no live Iris post |
| 5 | 04 integrates forms into AGENT_HANDOFF_PROTOCOL.md and RECOVERY_RUNBOOK.md. Incumbents update their own continuity separately | Recover a dependency and interrupted integration without transferring custody |
| 6 | Pilot owner records sanitized trial outcomes | Distinguish simulation, observation and missing evidence |
| 7 | Authorized coordinator updates GOVERNANCE_CHANGELOG.md and governance_adoption.json through the approved process and regenerates GOVERNANCE_ADOPTION_REGISTER.md | Numeric replies, implementation evidence and independent verification. Separate advisor limitations |

Keep #559 independent. If approved later, reconcile [master plan](../../../phd_basil_master_plan.md) and [roadmap](../ROADMAP.md), run `.venv\Scripts\python.exe BASIL/scripts/embed_dashboard_plan.py` and verify both generated pages and issue mappings. Publishing is separate.

## Cutover record

Record change ID, subject SHA, incumbent, receiver, included duties, exclusions, approval evidence, effective date, numeric replies, implementation evidence, independent disposition, rollback owner and last safe revision. Keep unknown fields pending. Reconcile existing requests to avoid duplicates. A merged document alone cannot transfer custody.

Run the [repository checks and review procedure](../../../../AGENTS.md) on each candidate. Recheck after every push. No phase changes research eligibility or permits live dispatch.
