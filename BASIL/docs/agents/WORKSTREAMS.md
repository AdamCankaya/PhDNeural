# Operational workstreams

These operational identifiers are distinct from research preview roadmap milestones A1–A2, B1–B3, C1–C3, D1–D2 and E1–E5. Preserve those milestone IDs, dependencies, deadlines and historical progress.

## Stream A — Engineering completion

Coordinated by Agent 04.

| Identifier | Priority | Evidence and dependency |
|---|---|---|
| STREAM-A-01 | Continuity and governance reconciliation | Reconciled owner records and agreed shared-file writer |
| STREAM-A-02 | Agent 03 implementation conflict resolution | Owner-reviewed resolution of model PR conflicts |
| STREAM-A-03 | Integration implementation conflict resolution | Owner-reviewed resolution of integration PR conflicts |
| STREAM-A-04 | Durable workspace preservation and recovery | Verified worktree, handoff and recovery evidence |
| STREAM-A-05 | Mandatory GitHub CI enforcement | Required checks and branch protection evidence |
| STREAM-A-06 | Combined implementation verification | Combined tests, P0 checks and independent verification |
| STREAM-A-07 | Controlled implementation review and merge coordination | Reviewed PR sequence and explicit owner handoffs |

Dependencies: reconcile continuity first, resolve model and integration conflicts, preserve workspaces, enforce CI, then run combined verification and coordinate review. Agent 04 coordinates engineering and technical readiness. Investigator retains release decisions.

## Stream B — Research authorization and scientific approval

Coordinated by Agent 07.

| Identifier | Priority | Evidence and dependency |
|---|---|---|
| STREAM-B-01 | Review the scientific decision package | Versioned package and documented investigator review |
| STREAM-B-02 | Review the independent scientific assessment | Independent findings and recorded dispositions |
| STREAM-B-03 | Obtain applicable institutional determination | Written determination from the appropriate institution |
| STREAM-B-04 | Obtain appropriate pathology and clinical review | Qualified reviewer comments and decisions |
| STREAM-B-05 | Confirm statistical analysis and eligibility decisions | Approved analysis and eligibility decisions |
| STREAM-B-06 | Designate an independent protected-data reviewer | Documented reviewer designation and independence |
| STREAM-B-07 | Coordinate endpoint and partition policy freeze | Versioned endpoint and partition decisions |
| STREAM-B-08 | Verify research authorization requirements | Evidence checklist resolved by the authorized human decision-makers |

Dependencies: assemble the decision package and independent assessment, obtain institutional and qualified clinical review, confirm analysis and eligibility, designate the reviewer, freeze endpoint and partition policy, and verify all authorization conditions. Agent 07 coordinates evidence and actions. Coordination does not grant authorization.

## Flow diagrams

```mermaid
flowchart TD
  A1[STREAM-A-01<br/>Continuity] --> A2[STREAM-A-02<br/>Model conflicts]
  A1 --> A3[STREAM-A-03<br/>Integration conflicts]
  A2 --> A4[STREAM-A-04<br/>Workspace recovery]
  A3 --> A4
  A4 --> A5[STREAM-A-05<br/>Mandatory CI]
  A5 --> A6[STREAM-A-06<br/>Combined verification]
  A6 --> A7[STREAM-A-07<br/>Controlled review and merge]
```

Text alternative: continuity reconciliation precedes conflict resolution. Workspace recovery and CI follow, then combined verification and controlled review.

```mermaid
flowchart TD
  B1[STREAM-B-01<br/>Decision package] --> B2[STREAM-B-02<br/>Independent assessment]
  B2 --> B3[STREAM-B-03<br/>Institutional determination]
  B3 --> B4[STREAM-B-04<br/>Clinical and pathology review]
  B4 --> B5[STREAM-B-05<br/>Statistics and eligibility]
  B5 --> B6[STREAM-B-06<br/>Independent reviewer]
  B6 --> B7[STREAM-B-07<br/>Endpoint and partition freeze]
  B7 --> B8[STREAM-B-08<br/>Authorization verification]
  H[Authorized human decision-makers] -. decide .-> B3
  H -. decide .-> B8
```

Text alternative: coordinated review and evidence gathering lead to authorization verification. Relevant institutional and human authorities make their own determinations. The flow does not assert that approval has been granted.

## Parallel responsibilities

```mermaid
flowchart TD
 I[Investigator] --> A[04 coordinates Stream A]
 I --> B[07 coordinates Stream B]
 A --> T[Technical verification record]
 B --> S[Human decisions and evidence]
 T --> R[Compare scopes and outstanding restrictions]
 S --> R
```

04 reports engineering blockers and 07 reports readiness independently. Neither stream can waive the other's requirements.

## Research authorization

```mermaid
flowchart TD
 A[07 checks dated evidence and exact scope] --> B{Applicable human decisions recorded?}
 B -->|No or unclear| X[Hold and escalate to investigator]
 B -->|Yes| C{Policy freeze and independent review complete?}
 C -->|No| X
 C -->|Yes| D{04 verifies P0 and technical gates?}
 D -->|No| X
 D -->|Yes| E{Authorized human confirms this action?}
 E -->|No| X
 E -->|Yes| F[Stay within documented scope and expiry]
```

Hold the affected action if evidence is absent, mismatched, expired or disputed. Technical success and agent recommendations grant no permission.

## Artifact lifecycle

```mermaid
flowchart TD
 S[Synthetic fixtures] --> T[Isolated test runs]
 T --> Q[Label as engineering evidence only]
 R[Authorized research inputs] --> P[Verify provenance and patient eligibility]
 P --> F[Reserve sealed test and split patients]
 F --> M[Fit preprocessing inside training folds]
 M --> V[Paired development evaluation]
 V --> H[Independent checks and human release review]
 U[Mixed or unknown provenance] --> X[Quarantine and investigate]
```

Synthetic outputs never enter research datasets, caches, metrics or claims. Preserve lineage through every transformation. Keep the independent test sealed until its separately approved use. No step asserts current research authorization.
