# Communication and Escalation

**DRAFT — PROPOSED OPERATING MODEL — NOT YET ADOPTED**

## Purpose

Use the lowest-friction communication channel that preserves the right evidence, authority, confidentiality, and continuity. Routine authorized peer collaboration should not depend on Sentinel relaying every message. Formal acceptance, governance adoption, and human decisions remain in their designated records.

## Communication routes

| Communication | Preferred channel | Owner and record |
|---|---|---|
| Informal conversation, introductions, ideas, lessons, recognition | BASIL Commons | Optional discussion; no assignment implied |
| Scientific question or literature discussion | Research Roundtable, Journal Club, or Sage's Methodology Forum | Sage or relevant topic steward summarizes material conclusions in the appropriate scientific record |
| Biological interpretation | Ask Iris materials or a direct authorized consultation route | Under current #574 proposal, Iris advice returns to Adam; retain source, uncertainty, and hypothesis labels |
| Technical alternatives or routine interface question | Direct authorized peer exchange under the communication matrix; Commons for public-safe learning | Affected owners decide within scope and document material interface decisions |
| BRCA assignment, handoff, response, contract change, integrity blocker | Issue [#520](https://github.com/AdamCankaya/PhDNeural/issues/520), for authorized senders only | Preserve message type, numeric reply reference, role, revision and active-session protocol |
| Formal assignment or ownership change | Investigator-approved coordination record and any required governance PR | Adam assigns or approves. A message or ACK does not transfer custody |
| Dependency change | Relevant controlled PR and the applicable coordination route | Owner states prior and new contract versions, affected owners, impact, and tests |
| Local technical blocker | Owner's controlled PR or authorized workstream route | Named owner, revision, blocking condition, safe next step |
| Cross-workstream blocker | #520 where applicable and Sentinel's integration record | Sentinel coordinates dependencies; investigator resolves reserved decisions |
| Governance distribution and adoption | Authoritative governance PR and adoption register | Current governance owner administers the approved process |
| Technical or scientific acceptance | Applicable PR, review memo, or evidence register | Non-producing reviewer records evidence and disposition |
| Human or institutional authorization | Approved investigator or institutional record | Clara coordinates supporting evidence; designated authority decides |
| Restricted material | Approved restricted location | Public discussion receives only a sanitized pointer |

The current #520 protocol requires active-session polling every five minutes during active work and before specified decisions and handoffs. Continue that established cadence for authorized participants. Do not add a background polling service, empty heartbeat, automatic reply, or assumption that a comment woke a stopped session.

Routine direct collaboration is already supported by the communication matrix. The matrix describes useful routes and does not grant task ownership or approval. Formal expansion of sender identities, governance duties, or Iris's permitted communication requires the applicable explicit governance approval.

## Communication flow

~~~mermaid
flowchart TD
    D["Commons or direct specialist discussion"] --> Q{"Does this affect a deliverable or decision?"}
    Q -->|"No"| C["Continue optional conversation"]
    Q -->|"Yes"| T{"What kind of outcome?"}
    T -->|"Technical contract"| P["Controlled PR or authorized #520 contract change"]
    T -->|"Scientific assessment"| S["Scientific review or methods record"]
    T -->|"Governance"| G["Governance PR and adoption register"]
    T -->|"Human decision"| H["Clara prepares decision evidence for Adam or qualified authority"]
    P --> V["Independent verification where required"]
    S --> V
    G --> V
    V --> R["Record disposition, uncertainty and next owner"]
    H --> R
    R --> L["Link a public-safe summary back to Commons"]
~~~

## Practical routing and response rules

### Direct peer consultation

1. Check the current charter and communication matrix for the intended participants and subject.
2. Address the specialist directly with the question, relevant revision, and the response needed.
3. Continue unrelated authorized work while waiting.
4. Record a material answer in the appropriate controlled project record.
5. Escalate only if the question crosses ownership, safety, research authorization, or institutional boundaries.

### Formal #520 messages

Preserve all existing message types and routing. Use the registered role identifier. Reference the exact numeric comment ID in each actionable response. State whether the message was received, tested, compatible, or blocked. Keep the last successfully processed numeric ID in private session or worktree state. If retrieval fails, keep the cursor and retry. Check immediately after resuming. Never ACK an ACK.

An acknowledgement means only what the protocol defines. It does not establish implementation, verification, current custody, research authorization, or acceptance.

### Blocker format

Use the established channel's syntax. The semantic content should identify:

~~~text
BLOCKER
Affected milestone and deliverable:
Current revision or contract:
Blocking fact and evidence:
Impact if unresolved:
Work that remains safe to continue:
Decision or action needed:
Responsible decision owner:
Next review point:
~~~

Do not include patient-derived records, credentials, private artifacts, raw logs, or sensitive local paths.

### Consultation request template

For optional Commons or direct specialist discussion:

~~~text
Subject:
Question or decision needed:
Relevant public-safe context:
Current revision or source:
What has already been checked:
Specific expertise requested:
Preferred response, if any:
Known uncertainty or limitations:
~~~

A consultation request is not a formal assignment. When work, a deadline, ownership, or acceptance is required, obtain the investigator-approved assignment and record it through the authorized channel.

## Escalation

| Condition | Immediate action | Destination |
|---|---|---|
| Unclear routine interface detail | Ask the affected peer and preserve the existing contract until resolved | Direct authorized route |
| Breaking or cross-owner change | Stop the affected contract change and notify impacted owners | Controlled PR and #520 if applicable |
| Integration conflict | Preserve both candidates and identify the failing dependency | Sentinel |
| Scientific disagreement | State competing interpretations and request evidence or independent reproduction | Sage and designated reviewer |
| Biological uncertainty | Separate established evidence from interpretation and hypothesis | Adam, with Iris advice only within approved scope |
| Governance or institutional ambiguity | Do not infer permission. Assemble the relevant decision evidence | Clara and Adam; qualified authority as applicable |
| Custody conflict, inactive owner, or uncertain release | Stop affected writes and preserve state | Adam and existing recovery process |
| P0, privacy, provenance, or authorization concern | Hold the affected activity, preserve safe evidence, and escalate immediately | Sentinel, Adam, and applicable qualified authority |
| Unresolved material assurance finding | Keep the affected acceptance or release pending | Adam and non-producing reviewer |

A temporary working-group lead may coordinate status and evidence. The lead may not grant another agent file access, transfer a permanent workspace, clear a research hold, or replace human approval.

## Handoffs and continuity

Use the existing role handoff files and recovery runbook. When an authorized working group is active, add a compact section with:

~~~text
WORKING GROUP
Group and milestone:
Lead and confirmed participants:
Scope and excluded scope:
Owned deliverable and current revision:
File owner and custody evidence:
Dependencies, each with owner and status:
Latest processed coordination ID, kept privately where required:
Unanswered questions and assigned recipient:
Scientific or technical disagreement and dissent:
Pending reviews and acceptance criteria:
Safe work that may continue:
Exact next action:
Conditions requiring investigator escalation:
~~~

The incumbent retains custody until explicit release, receiving ownership, or supervised reassignment is recorded. An ACK, timeout, inactive session, completed assignment, or comment grants no authority. A replacement session must reconcile workspace, branch, status, HEAD, unpublished work, PR state, handoffs, decisions, and pending communications before writing.

For a material session migration, the incumbent records the handoff and open obligations. The receiver confirms scope and custody. If the incumbent cannot do so, Adam supervises recovery under the existing runbook. Sentinel coordinates technical recovery but does not automatically receive another role's workspace.

## Converting Commons outcomes to project records

The discussion owner or relevant domain owner should create a concise durable summary when a Commons exchange changes an interface, scientific recommendation, governance interpretation, or investigator decision. Record:

- The original discussion link.
- The exact claim or proposal.
- Relevant revisions and evidence.
- Who owns the next step.
- Independent review requirements.
- Decision status, dissent, and remaining uncertainty.

Use the controlled PR, issue, governance register, review memo, or authorization record appropriate to the outcome. Link back to the discussion only when the link is public-safe. Do not treat a Commons poll, reaction, or informal consensus as approval.

## Adoption dependency

This communication model may be used as a planning reference. Any change to authoritative sender permissions, recurring assignments, governance ownership, or #520 routing requires an approved governance revision and adoption evidence. Existing direct authorized exchanges can continue under current rules.

## References

- [Communication Matrix](../../agents/COMMUNICATION_MATRIX.md)
- [Agent Coordination Protocol](../../agents/AGENT_COORDINATION_PROTOCOL.md)
- [Agent Handoff Protocol](../../agents/AGENT_HANDOFF_PROTOCOL.md)
- [Recovery Runbook](../../agents/RECOVERY_RUNBOOK.md)
- [Governance Change Protocol](../../agents/GOVERNANCE_CHANGE_PROTOCOL.md)
- [Issue #520](https://github.com/AdamCankaya/PhDNeural/issues/520)
- [Iris proposal, PR #574](https://github.com/AdamCankaya/PhDNeural/pull/574)
