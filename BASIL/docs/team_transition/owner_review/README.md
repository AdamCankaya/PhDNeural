# Operating model amendments for owner review

Base c2cdc04 includes #583 (9e93e32) and #584 (c2cdc04). Adam approved both merges and a separate review draft. These nine patches are review material. Merging this directory changes no governing file. No owner has transferred custody or supplied an adoption receipt here.

## Review by custody

| Candidate | Recipient and review boundary |
|---|---|
| governance.patch | 04 serializes shared edits. 07 checks authority, record consistency and receiving inventory. Keep existing responsibility rows and validator until the separate cutover below. |
| charter-01.patch | Atlas reviews acquisition engineering, provenance and dependency ownership. |
| charter-02.patch | Ada reviews model engineering and B/C interface duties. |
| charter-03.patch | Max reviews evaluation, reproducibility and existing baseline implementation. |
| charter-04.patch | Sentinel reviews retained technical duties and the release boundary. |
| charter-05.patch | Sage reviews methodology, independent acceptance and current A2 coordination. |
| charter-06.patch | Athena reviews scholarship and proposed curation. |
| charter-07.patch | Clara reviews adoption duties and separate human decision evidence. |
| commons.patch | Athena checks the existing ten discussions, consultation templates and restricted advisor text. The authorized Commons editor reconciles #569 and #574 before any adoption. No platform action. |

Inspect each candidate against the approved base. From the repository root use `git apply --check --whitespace=error BASIL/docs/team_transition/owner_review/charter-01.patch` to check applicability without writing the charter. A clean check grants no authority. Only the confirmed incumbent may integrate an agreed change in their own scoped PR after reconciling live revisions and outstanding work. Never apply the bundle to a live shared workspace. Record owner differences and recheck the new head. Require current-head Gemini and explicit human approval for every PR.

## Order and acceptance

1. Reconcile [the open inventory](../README.md) with all current replies, the seven operational records and the restricted advisor annex. Return exact patch, target revision, impact, proposed changes or blocker and continuity plan on authorized routes. This draft issues no formal notice. Avoid duplicate notices.
2. Under current accountability, 04 coordinates a reviewed G2 entry with an allocated ID, approval reference and applicability. Preserve GOV-2026-002 history. Stage shared amendments and accepted role changes separately. Reconcile competing governance PRs. Keep 08 outside the execution registry. Use [the eight-role record](../Adoption.csv) separately from the seven-ID validator.
3. **Technical cutover dependency.** At this base BASIL/scripts/validate_agent_continuity.py lines 124–133 requires exactly 32 responsibility rows and the literal 04/04 permanent adoption assignment. Leave it intact now. Before cutover 04 must integrate a separately reviewed revision-bound rule and matching matrix with the authorized owners. Test the old 04/04 state, approved 07/07 state, missing authority, premature switch, mixed owners, stale revision, conflicted verifier and rollback. Require all existing role, shape, independence and sender checks throughout. A permissive list accepting either owner is insufficient.
4. Complete the [transfer receipt](../Transfer.md). Require 04 handover, 07 explicit numeric receipt, conflict-free independent assessment and approved effective revision and UTC time. Update the authoritative source and regenerate the register through the approved process. Until then 04 retains sole accountability. Afterward 07 administers the register and 04 integrates technical changes. On conflict hold the affected change, preserve the last safe record and obtain an explicit versioned reversal and receiver confirmation.
5. Preserve [pilot](../Pilot.md) custody and reviewer gates. Adam left appointments pending. Track the four-week operational windows separately. Reconcile owner evidence, report missing obligations and obtain independent verification before declaring adoption.

## Recovery

Resume from the two merged heads and the reviewed draft head. Compare branch, status, changes, custody and permissions first. Retrieve owner replies, reconcile the [decision queue](../Decisions.csv) and restart at the first missing gate. The temporary coordinator owns follow-up until permanent receipt. Neither a role request nor a timeout activates a session.
