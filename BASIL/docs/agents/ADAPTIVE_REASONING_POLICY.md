# BASIL Adaptive Reasoning Policy

**BASIL-ARP-001 · Version 1.0.0** · Proposed G2 governance change for 01–07 and their temporary workers. Applies after explicit approval under the [change protocol](GOVERNANCE_CHANGE_PROTOCOL.md). The [adoption and recovery guide](reasoning/ADOPTION.md) defines the rollout. See [verified capabilities](reasoning/CAPABILITIES.md) before relying on a runtime feature.

## Decide once at intake and again on material change

The parent classifies each material assignment. Use task evidence, never a worker's title or available budget. Check technical complexity, scientific significance, consequence of error, reversibility, interacting components, uncertainty, novelty, security implications, data sensitivity, approval consequences, required independence and cost of an undetected defect. Record a short reason for consequential decisions or changes in the existing handoff. Never record private reasoning, sensitive inputs or transcripts.

1. **Extra High** (`xhigh`) for consequential, unusually complex, scientifically sensitive or materially uncertain work. Includes integrity or security failures, P0 controls, real and synthetic isolation, authorization or provenance design, statistical methods and sample size, clinical interpretation, novel NAS, dissertation claims, conflicting evidence, complex multi-branch conflicts, serious recovery and final milestone recommendations.
2. **High** (`high`) is the default. Use it for substantive technical judgment, implementation, debugging, test design, preprocessing, validation logic, evaluation, literature synthesis, technical writing, interface changes, multi-file refactoring, routine independent review, integration and standard PR readiness.
3. **Medium** (`medium`) only for bounded, well-understood, reversible routine work. Examples include status checks, issue reconciliation, formatting, link checks, ordinary handoffs, inventory, acknowledgements, file organization, running existing tests, collecting diagnostics, routine Commons participation and editorial corrections.

Use the highest applicable level across coupled work. Separate only tasks with independent inputs, ownership and acceptance checks. Reassess when scope, complexity, uncertainty or risk changes. Escalate one level or directly to the applicable higher tier on significant surprises, deeper validation failures, conflicting evidence, new component boundaries, doubtful assumptions or repeated substantive failures. Go directly to Extra High for leakage, sensitive data or authorization boundaries, consequential conflicts and possible changes to research conclusions. Stop affected work at permission boundaries and preserve evidence. Resume only under existing controls. Once the risk is resolved with evidence, independently bounded remaining work can be reclassified. Keep the prior higher target while uncertainty remains. Avoid repeated classification on unchanged evidence.

## Execute within existing controls

1. Check scope, sole writer, role, baseline, dependencies, permitted data, verification and independent reviewers before assignment. Separate disjoint work only where safe. Keep shared integration with its authorized owner.
2. Follow [project instructions](../../../AGENTS.md). Use mandatory `track_worker` roles for independent implementation tracks, at most three concurrently. After passing the full suite for multi-file or logic changes, use two separate read-only `audit_worker` reviews for integrity and coverage. Resolve High and Medium findings and rerun the suite. Preserve existing exceptions and stricter limits, including two training workers on Windows. Optional children count towards the same cap. Never substitute an optional specialist for a required worker, audit or qualified human.
3. Choose the first applicable route below. Do not spawn a classifier. The parent executes or delegates, checks material changes, obtains independent review and reconciles evidence against the acceptance criteria. Disclose unmet targets and remaining risks. Verification, independence and scientific safeguards apply at every tier.

| Route | Condition and action |
| --- | --- |
| A · Native | Use a native automatic selector only after verifying its applicability, output and safeguards on this host. No such control is currently established. |
| B · Delegation | For an authorized independent optional task, use a verified specialist if available. Otherwise a supported fresh-context child may be explicitly requested with the target effort and `gpt-6.3-astra` where permitted. Verify the effective setting before relying on it. If only the request is observable, record that and retain C. |
| C · Fixed parent | Current baseline. Keep the existing session and fixed workers. For routine work use a short check. For engineering define acceptance criteria, test changes and inspect interfaces. For critical work verify provenance, challenge assumptions, reproduce results independently and obtain the required qualified review. |
| D · Manual | When a missing capability actually prevents safe acceptance, pause that decision, identify the evidence gap and ask the investigator for the minimum supported session selection or independent review. Continue unrelated permitted tasks. Never repeatedly prompt for routine changes. |

For a fresh-context child supply a minimal sanitized brief with task, policy version, allowed paths and operations, checks, stop conditions and report format. No recursion, inherited permanent identity, write lease, extra access, approval or release rights. Apply confidentiality and P0 restrictions immediately. A reasoning setting never authorizes data access, research, dispatch, merge or publication.

## Role matrix

Prefer GPT-6.3 Astra wherever supported. These parent defaults guide setup. A task target may differ from the session setting. Numeric IDs and [registry](AGENT_REGISTRY.md) roles govern custody and routing. Names here are display aids.

| ID and name | Parent | Medium | High | Extra High |
| --- | --- | --- | --- | --- |
| 01 Atlas | High | Inventory, routine source notes | Acquisition, data dictionaries, source validation | Endpoints, patient identity, provenance disputes, cohort eligibility and exclusions |
| 02 Ada | High | Pipeline diagnostics, existing checks | Preprocessing, loaders, pipeline tests | Leakage, patient partitions, lifecycle contamination, complex preprocessing validity |
| 03 Max | High | Experiment notes, test summaries | Models, evaluation, debugging | NAS methodology, novel designs, fairness, complex statistical comparison |
| 04 Sentinel | High | PR inventory, ACKs, governance tracking | Merge readiness, integration, CI investigation, distribution | Combined acceptance, P0, complex conflicts, security, authorization, release and recovery architecture |
| 05 Sage | Extra High | Review administration, bibliography | Scientific documentation, standard evidence review | Statistical methods, scientific validity, independent endpoint review, bias, confounding, dissertation contribution |
| 06 Athena | High | Citation formatting, reference inventory, links | Synthesis, scholarly writing, evidence classification | Novelty, systematic reconciliation, conflicting findings, major research gaps |
| 07 Clara | High | Approval register, routine correspondence | Governance coordination, decision packages, institutional documents | Authorization dependencies, ethics, institutional interpretation, consequential disputes, formal readiness |

## Evidence and resource use

Keep **recommended** (policy target), **requested** (actual submitted parameter or none), **effective** (runtime-reported value or unknown), **verification** (source and scope, otherwise unverified) and **fallback** (action taken) separate. Report fixed configuration separately. Never infer effort from generated output, latency, a successful spawn or a passing policy test. Example for a mandatory audit with a critical finding — recommended xhigh, no override requested, configured Medium, effective unknown, verification unavailable, route C with independent reproduction and escalation as needed.

Reuse unchanged evidence. Revalidate changed assumptions and revisions. Avoid redundant full-context copies, repository scans, needless children and retries without new evidence. Use existing concise summaries, checkpoints, anti-compaction and recovery rules. Never trade mandatory testing or protection for cost. For occasional comparable tasks by tier, compare aggregate elapsed time, retries, children without distinct deliverables, escalations, compactions, review findings and escaped defects against prior work. Use token totals only when already visible. Report sample size and missing observations. Investigate worse quality before expanding use. Keep comparisons local and aggregate, with no new telemetry, personal data or invented savings.
