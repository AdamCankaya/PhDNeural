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

The current division of duties continues until the corresponding approved role amendments take effect. Each specialist coordinates routine questions within existing authority. Only recurring adoption administration transfers from 04 to 07 at the verified G2 cutover. This leaves 07?s existing investigator decision coordination in place. No change to dispatch or automation is authorized.

## Communication relationship diagram

```mermaid
flowchart TD
 I["04 · Integration and verification"] <-->|All roles| E["01 · 02 · 03"]
 I <-->|All roles| S["05 · 06 · 07"]
 E <-->|Evidence, methods and governance| S
 E --- A["01 ↔ 02 ↔ 03 ↔ 01"]
 S --- B["05 ↔ 06 ↔ 07 ↔ 05"]
```

Text alternative: the table lists routine pairings among seven operational roles. Existing technical integration remains with Agent 04. Governance administration changes to Agent 07 only at the effective G2 cutover. Iris (08) is a separately recorded restricted advisor, not an operational sender.

## Routing and authority

Use the [coordination protocol](AGENT_COORDINATION_PROTOCOL.md) for the exact envelope, numeric replies, ACK and five-minute in-session checks. A message conveys information. An assignment specifies a deliverable. A handoff describes recoverable state. Only documented release or investigator reassignment followed by verified acquisition transfers write ownership. Dispatch can start a session only under authorized controls. Technical verification demonstrates behavior. Scientific approval records qualified judgment. Research authorization permits a specific action under documented conditions.

The [registry](agent_registry.json) defines A, B, C, INTEGRATION, SCIENTIFIC_REVIEW, SCHOLARSHIP and RESEARCH_GOVERNANCE. ALL addresses participating roles within scope. Follow the [05 and 06 registration record](https://github.com/AdamCankaya/PhDNeural/pull/532). Agent 07 is registered. Use governance PRs for 07. No #520 sender right has been granted. Use scoped PRs outside the BRCA preview. Temporary workers never impersonate a permanent sender.

## Distribution of approved changes

Before the G2 cutover, Agent 04 identifies affected roles, distributes one scoped request through authorized routes, collects numeric replies and maintains the [register](GOVERNANCE_ADOPTION_REGISTER.md). After the recorded effective cutover, Agent 07 performs those recurring administrative duties. Each owner returns implementation evidence or blockers using the approved durable record. The investigator retains decisions and approval. Escalate unresolved authority conflicts to the investigator. Keep BRCA cross-references on #520 within its defined scope and substantive governance replies on the authoritative PR.


## Specialist routing and restricted advisory participation

Routine data acquisition and provenance questions go to 01. Model engineering and interfaces go to 02, with direct interface coordination with 03. Evaluation questions go to 03, with methodological consultation to 05. Route scholarship to 06 and add Commons curation only after the applicable owner amendment takes effect. Existing human decision evidence goes to 07. Adoption administration goes to 04 before cutover and to 07 afterwards. Technical integration conflicts go to 04. Research authorization goes to Adam and applicable qualified authorities.

Iris (08) may advise on biological interpretation only through the currently authorized investigator-mediated route. Do not address or represent her as a GitHub sender. Preserve all #520 sender restrictions, numeric replies, polling rules and durable-record requirements. A message does not activate an inactive session. Direct peer discussion does not transfer custody or authority.
