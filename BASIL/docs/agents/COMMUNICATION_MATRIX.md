# Inter-agent communication matrix

Use the coordination identifiers in the canonical registry. This matrix describes useful routes, not task assignment, ownership transfer or approval. Preserve the established #520 message format, numeric reply references, acknowledgement rules and active-session polling requirements in the coordination protocol.

| First ID | Second ID | Coordination purpose |
|---|---|---|
| 01 | 02 | Source data, eligibility and preprocessing contracts |
| 01 | 03 | Endpoint definitions, class ordering and evaluation policies |
| 01 | 04 | Acquisition evidence and technical integration |
| 01 | 05 | Independent scientific validation |
| 01 | 06 | Verified acquisition evidence for scholarly descriptions |
| 01 | 07 | Clinical and institutional decision requirements |
| 02 | 03 | Data representations, partitions and model input contracts |
| 02 | 04 | Data lineage and integration verification |
| 02 | 05 | Sampling, preprocessing and statistical validity |
| 02 | 06 | Verified preprocessing descriptions |
| 02 | 07 | Protected data handling and partition policy |
| 03 | 04 | Integration, provenance and technical readiness |
| 03 | 05 | Statistical evaluation and model comparison |
| 03 | 06 | Verified model evidence and limitations |
| 03 | 07 | Approved evaluation and analysis requirements |
| 04 | 05 | Independent technical and scientific review coordination |
| 04 | 06 | Verified revisions, evidence boundaries and claim verification |
| 04 | 07 | Technical readiness evidence and governance requirements |
| 05 | 06 | Scientific evidence, citations and novelty |
| 05 | 07 | Scientific decisions and approval requirements |
| 06 | 07 | Academic claims, disclosures and publication eligibility |

## Distinct coordination responsibilities

Agent 04 coordinates Stream A and cross-agent integration, automation, verification and technical readiness. Agent 07 coordinates Stream B, research readiness, scientific decisions, institutional requirements and investigator action items. Each role retains its documented independence and authority limits.

## Communication relationship diagram

```mermaid
flowchart LR
  A[01 — BASIL | Data Acquisition & Clinical Endpoints]
  B[02 — BASIL | Data Engineering & Preprocessing]
  C[03 — BASIL | Machine Learning & Model Evaluation]
  I[04 — BASIL | Integration, Automation & Research Integrity]
  S[05 — BASIL | Scientific & Statistical Review]
  L[06 — BASIL | Literature Review & Dissertation Development]
  G[07 — BASIL | Research Governance & Scientific Approvals]
  A --- B
  A --- C
  A --- I
  A --- S
  A --- L
  A --- G
  B --- C
  B --- I
  B --- S
  B --- L
  B --- G
  C --- I
  C --- S
  C --- L
  C --- G
  I --- S
  I --- L
  I --- G
  S --- L
  S --- G
  L --- G
```

Text alternative: the communication matrix lists every unique pair among seven roles. Agent 04 coordinates technical integration with all roles. The stated pair purposes guide the other routes.

## Routing and authority

Use the [coordination protocol](AGENT_COORDINATION_PROTOCOL.md) for the exact envelope, numeric replies, ACK and five-minute in-session checks. A message conveys information. An assignment specifies a deliverable. A handoff describes recoverable state. Only documented release or investigator reassignment followed by verified acquisition transfers write ownership. Dispatch can start a session only under authorized controls. Technical verification demonstrates behavior. Scientific approval records qualified judgment. Research authorization permits a specific action under documented conditions.

The [registry](agent_registry.json) defines A, B, C, INTEGRATION, SCIENTIFIC_REVIEW, SCHOLARSHIP and RESEARCH_GOVERNANCE. ALL addresses participating roles within scope. Follow the [05 and 06 registration record](https://github.com/AdamCankaya/PhDNeural/pull/532). Do not send as 07 until registration and routing are confirmed. Use scoped PRs outside the BRCA preview. Temporary workers never impersonate a permanent sender.
