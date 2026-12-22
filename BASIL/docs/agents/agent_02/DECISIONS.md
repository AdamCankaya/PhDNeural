# Agent B decisions

## Identity
Agent: 02

## Decisions

### A02-DEC-0001

Date: 2026-12-21
Context: The provisional endpoint changed while the loader and partition interface were under development.
Decision: Pin the A2 v1 mapping and split rules and constrain receipt replay to development.
Alternatives: Earlier overall stage bridge. Other alternatives undocumented.
Evidence: PR #522 at 66a5624, BASIL/docs/research/BRCA_B_PROGRESS.md.
Consequences: Revalidate parent lineage and isolation before accepting a new interface.
Authority: Agent B implementation record only.
Approval: Provisional engineering evidence. Scientific authorization unverified.
Supersedes: NONE

### A02-DEC-0002

Date: 2026-12-21
Context: P0 isolation and independent replay of fixture parents.
Decision: B 1.0.0 removes persistence and requires verified parent and typed fold evidence.
Alternatives: Earlier path-backed and unsigned interfaces.
Evidence: PR #522 at 95a9271 and #520 comments 7923527422 and 7923556225.
Consequences: Update older contract documentation and retest consumers. Preserve the A2 policy pin.
Authority: B contract publication.
Approval: Provisional engineering only. Independent acceptance pending.
Supersedes: NONE
