# BASIL current-state organizational assessment

**DRAFT — PROPOSED OPERATING MODEL — NOT YET ADOPTED**
Reference revision: `7c0466b85024526f84eb38ba2ebbc383ad1de287`
Assessment date: 24 December 2026

## Purpose and evidence

This assessment describes the organizational state evidenced in the repository and live GitHub records. It does not confer authority, adopt policy or change research status. Sources include the [agent registry](https://github.com/AdamCankaya/PhDNeural/blob/main/BASIL/docs/agents/agent_registry.json), [organizational structure](https://github.com/AdamCankaya/PhDNeural/blob/main/BASIL/docs/agents/ORGANIZATIONAL_STRUCTURE.md), [responsibility matrix](https://github.com/AdamCankaya/PhDNeural/blob/main/BASIL/docs/agents/RESPONSIBILITY_MATRIX.md), continuity records, Commons documentation, research plans, and live issues and PRs. The inspected checkout was a separate CI branch and was preserved.

## Current status

| Area | Evidence-based state | Classification |
|---|---|---|
| Seven operational roles | IDs 01–07 are in the accepted registry and role charters | Implemented |
| Seven-role governance, [PR #535](https://github.com/AdamCankaya/PhDNeural/pull/535) | Merged; adoption register still shows independent verification pending for 01–07 | Approved change, adoption incomplete |
| Illustrated Commons, [PR #548](https://github.com/AdamCankaya/PhDNeural/pull/548) | Merged | Implemented |
| Commons 2.0, [PR #566](https://github.com/AdamCankaya/PhDNeural/pull/566) | Merged; further adoption evidence is being tracked | Implemented, adoption incomplete |
| Commons administration, [PR #569](https://github.com/AdamCankaya/PhDNeural/pull/569) | Open | Proposed |
| Dispatch, [PR #536](https://github.com/AdamCankaya/PhDNeural/pull/536) | Components exist, automatic execution remains disabled, incumbents retain custody | Implemented infrastructure, uncommissioned execution |
| Adaptive reasoning, [PR #559](https://github.com/AdamCankaya/PhDNeural/pull/559) | Open | Proposed |
| Merge governance, [PR #565](https://github.com/AdamCankaya/PhDNeural/pull/565) | Open | Proposed |
| Gemini reviewer, [PR #580](https://github.com/AdamCankaya/PhDNeural/pull/580) | Merged; label-controlled review workflow applies | Implemented |
| Gemini adoption, [PR #573](https://github.com/AdamCankaya/PhDNeural/pull/573) | Open | Adoption pending |
| Iris advisor, [PR #574](https://github.com/AdamCankaya/PhDNeural/pull/574) | Investigator appointment documented in the draft. Governance is pending and the posting gateway is uncommissioned | Restricted advisor, implementation pending |
| Signed governance receipts, [PR #575](https://github.com/AdamCankaya/PhDNeural/pull/575) | Open | Proposed |
| P0 combined controls, [PR #523](https://github.com/AdamCankaya/PhDNeural/pull/523) | Open | Implementation incomplete |

An older dispatch adoption checklist calls #536 a disabled proposal. Reconcile that wording with the merged infrastructure while preserving its disabled state. No session, acknowledgment, timeout or message releases workspace custody.

## Permanent identities and charters

| ID | Name and title | Personality | Current charter |
|---|---|---|---|
| 01 | **Atlas** — Data Acquisition & Clinical Endpoints | The Investigator | Acquisition, provenance, inventory, eligibility and endpoint construction |
| 02 | **Ada** — Data Engineering & Preprocessing | The Architect | Data loaders, patient partitioning, preprocessing and feature interfaces |
| 03 | **Max** — Machine Learning & Model Evaluation | The Innovator | Model development, neural architecture search and evaluation |
| 04 | **Sentinel** — Integration, Automation & Research Integrity | The Operations Director | Integration, shared controls, verification and operational coordination |
| 05 | **Sage** — Scientific & Statistical Review | The Constructive Skeptic | Scientific validity, statistical methods and research defensibility |
| 06 | **Athena** — Literature Review & Dissertation Development | The Scholar | Literature, novelty, scholarly synthesis, dissertation and manuscripts |
| 07 | **Clara** — Research Governance & Scientific Approvals | The Doctoral Research Guide | Governance evidence, institutional readiness and human approval coordination |
| 08 | **Iris** — Biological Expert Advisor | The Biological Interpreter | Restricted biological interpretation and advice to Adam |

The accepted registry and directory describe seven operational agents. Iris's identity and limited advisory role appear in the open #574 proposal, not in the accepted seven-role registry. She has no execution lease, repository write rights, #520 sender designation or commissioned external posting gateway. Keep her separate from operational role counts and adoption records until applicable governance is resolved.

## Organizational diagram

```mermaid
flowchart TB
  PI["Adam · Principal Investigator"]
  S["04 Sentinel · integration and integrity"]
  A["01 Atlas · acquisition and endpoints"]
  B["02 Ada · data engineering"]
  C["03 Max · models and evaluation"]
  G["07 Clara · governance evidence"]
  M["05 Sage · scientific review"]
  L["06 Athena · scholarship"]
  I["08 Iris · restricted advisor"]
  PI --> S
  PI --> G
  PI --> M
  PI --> L
  PI --> A
  PI --> B
  PI --> C
  PI -. advice through authorized route .-> I
  S --- A
  S --- B
  S --- C
  S --- G
  A --- B
  B --- C
```

Lines indicate collaboration and dependency, not general supervisory authority. Research and institutional determinations remain with Adam and qualified human authorities.

## Workstreams and actual bottlenecks

The live snapshot contained 17 open PRs, including six explicitly marked `[04]`. #520 had 278 comments. Sentinel is coordinating cross-track integration, P0 and verification evidence, governance change requests and adoption administration, recovery, dependency follow-up and review readiness. These are observable concentration points. There is no measured hours or response-time telemetry, so an assertion that Sentinel is objectively overloaded would be unsupported.

Commons has six documented categories and persistent topic threads. The directory records earlier contributions by Ada, Sage and Athena and recent Commons 2.0 activity. These records do not establish current participation by all agents or awaken inactive sessions. The available GitHub MCP interface did not expose direct Discussions enumeration, so a full live participation census remains open.

The 30 April 2027 preview assigns A1/A2 to Atlas, B1–B3 to Ada, and C1–C3 to Max, with Sentinel coordinating integration. Protect those assignments and the active #492 and #520 records. Keep operational Stream A/B identifiers distinct from research milestones A1–E5.

## Assessment conclusion

The immediate bottleneck is the concentration of operational administration and cross-track integration in 04, not a lack of domain specialists. The evidence supports distributing routine domain coordination and governance evidence administration while keeping combined integration, P0 oversight and recovery coordination with Sentinel. Technical assurance must use a non-producing reviewer. Preserve the existing role charters and resolve proposed scope changes through the governance protocol before adopting them.
