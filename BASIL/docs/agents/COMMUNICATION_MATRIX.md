# Inter-agent communication matrix

All seven roles route merge requests and evidence to 04 on the relevant PR. 04 returns verified SHA or blockers and bundles reserved decisions for the investigator. 07 coordinates human evidence. Follow the [merge policy](PR_MERGE_AND_RELEASE_POLICY.md).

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
flowchart TD
 I["04 · Integration and verification"] <-->|All roles| E["01 · 02 · 03"]
 I <-->|All roles| S["05 · 06 · 07"]
 E <-->|Evidence, methods and governance| S
 E --- A["01 ↔ 02 ↔ 03 ↔ 01"]
 S --- B["05 ↔ 06 ↔ 07 ↔ 05"]
```

Text alternative: the communication matrix lists every unique pair among seven roles. Agent 04 coordinates technical integration with all roles. The stated pair purposes guide the other routes.

## Routing and authority

Use the [coordination protocol](AGENT_COORDINATION_PROTOCOL.md) for the exact envelope, numeric replies, ACK and five-minute in-session checks. A message conveys information. An assignment specifies a deliverable. A handoff describes recoverable state. Only documented release or investigator reassignment followed by verified acquisition transfers write ownership. Dispatch can start a session only under authorized controls. Technical verification demonstrates behavior. Scientific approval records qualified judgment. Research authorization permits a specific action under documented conditions.

The [registry](agent_registry.json) defines A, B, C, INTEGRATION, SCIENTIFIC_REVIEW, SCHOLARSHIP and RESEARCH_GOVERNANCE. ALL addresses participating roles within scope. Follow the [05 and 06 registration record](https://github.com/AdamCankaya/PhDNeural/pull/532). Agent 07 is registered. Use governance PRs for 07. No #520 sender right has been granted. Use scoped PRs outside the BRCA preview. Temporary workers never impersonate a permanent sender.

## Distribution of approved changes

The investigator sends the decision once to 04. Agent 04 identifies affected roles, publishes one scoped request, collects numeric replies and links evidence in the [register](GOVERNANCE_ADOPTION_REGISTER.md). Affected roles return evidence or blockers to 04. Escalate unresolved conflicts to the investigator and require independent acceptance for 04. Keep BRCA cross-references on #520 and substantive governance replies on the authoritative PR.
