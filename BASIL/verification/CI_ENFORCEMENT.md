# Main branch check enforcement · proposed change

## Live enforcement · 24 December 2026 UTC

The [main rules query](https://api.github.com/repos/AdamCankaya/PhDNeural/rules/branches/main) returned required GitHub Actions context `review` (integration 15368). The classic protection query showed administrator enforcement and zero required approving reviews. Human approval and independent technical review still apply. None of the four P0 contexts below was returned as required. [Hosted correction](INTEGRATED_REPLAY.md) passed. M3 remains open pending separate administrator authorization and independent blocking proof. Preserve the existing review rule and all other protections. No configuration changed.

## Historical status

**23 December 2026 UTC.** Main had no required status contexts and no active branch rule returned in the rules query. Admin enforcement was enabled. No setting changed. The mandatory replay now requires B readiness and both cross-component boundary modules plus exact source pins. The A1 refusal defect still blocks this run. See [current evidence](INTEGRATED_REPLAY.md). Recheck successful combined and container jobs and independent enforcement before closing M3.

## Live protection check · 23 December 2026 UTC

Before #560 and #561 the main protection API confirmed enforced administrators, zero required approving reviews and no required checks or active main rules. PR jobs and post-merge tests passed for those two PRs. #523 still fails the mandatory combined rehearsal on eight incorrect receipt-origin outcomes. That failure must remain visible. No protection edit or enforcement claim. Require corrected probes, stable check names and controlled refusal evidence after separate administrative approval.

## Recheck · 22 December 2026 UTC

The main protection read returned no required status checks, zero required approving reviews, enforced administrators and no applicable branch rules. No administrative change was made. [P0 on the integrated PR](https://github.com/AdamCankaya/PhDNeural/actions/runs/51033966870) and [units and continuity](https://github.com/AdamCankaya/PhDNeural/actions/runs/51033966923) expose all four names. A previously green unit job can coexist with a rejected origin probe. Hold adoption of the proposed rules until trusted workflows land, the receipt failure is corrected and the names run on every applicable event. A failing job alone cannot prove a merge was prevented.

**M3 is open.** This file and [the proposed payload](proposed-main-ruleset.json) do not change repository settings. On 21 December local time, the main protection API reported required reviews configured with zero required approvals, administrator enforcement enabled, no force pushes or deletions, no required status checks and no active repository rulesets. A green run alone supplies no merge enforcement.

## Four required contexts

| Check | Producer | Evidence required |
| --- | --- | --- |
| Mandatory combined BASIL P0 | [basil-p0.yml](../../.github/workflows/basil-p0.yml) | Full Git history, locked CPU environment, reviewed pins and contracts, positive replay and all mandatory negative tests without skips |
| Synthetic container isolation | Same workflow | Hosted Linux Docker build, safe startup, explicit denials for arguments, environment, mounts, identity and substituted storage |
| BASIL unit tests | [basil-tests.yml](../../.github/workflows/basil-tests.yml) | Compile and full pytest, including previous unittest modules, using the same Python 3.14.8 lock as combined verification |
| BASIL continuity validation | Same workflow | Standalone offline validator and required recovery tests. Validator uses the standard library. Pytest is installed explicitly. |

Both workflows subscribe to pull requests and merge groups without path or branch restrictions. Main and Integration pushes exercise the same jobs. No documentation shortcut, job condition, optional dependency fallback or permitted skip. The tests require read-only contents, hosted runners and pinned actions. Checkout does not persist credentials. No patient source, private manifest or research credential is required. The unit job replaces the previous filtered Python 3.11 unittest invocation with full locked pytest discovery. This job does not certify legacy runtime compatibility.

## Activation procedure for an authorized administrator

1. Do not require contexts absent from main. Land and verify the reviewed workflows first. Confirm all upstream pins are reachable by full checkout after review. Keep merged histories reachable. Do not delete a peer branch containing the only reachable pin. Require review of all workflow, lockfile, manifest, verification and test changes. A check name and GitHub Actions app identity alone cannot prove which workflow produced it.
2. Capture a fresh read of main protection, active branch rules and all repository rulesets. Compare to the baseline above. Reassess any new rule, conflicting names or external branch requirements. Confirm the four names have distinct check runs from GitHub Actions app 15368 on the exact PR merge candidate, each reporting success from its intended file. Confirm an ordinary documentation-only PR also completes. Fork approval may require a maintainer.
3. With explicit investigator administration approval, POST the [exact payload](proposed-main-ruleset.json) once to `/repos/AdamCankaya/PhDNeural/rulesets`. Record the returned rule ID and before/after evidence. The additive branch ruleset applies to main only, grants no bypass and requires an up-to-date branch with all four contexts. Do not replace classic protections, relax review rules or enable a merge queue. Recheck after every earlier merge because strict checks may invalidate approvals or require a refreshed candidate.
4. GET the new rule by ID, effective `rules/branches/main` and existing protection. Compare context names, provider IDs, strict mode, admin enforcement, reviews and bypass list. On controlled unmerged PRs verify a missing or deliberately failing required check prevents merge and a fresh passing documentation PR supplies all four contexts. Capture check conclusions, PR merge state, rule evaluation and independent reviewer sign-off. Do not attempt a bypass or actually merge a negative control. Only then reassess M3.
5. If the new rule causes an outage, stop merges, repair the workflow first and retest. With separate rollback authorization only, remove **only** the newly recorded ruleset ID after verifying its exact ownership and contents against the stored payload. Recheck all pre-existing rules and protection against the snapshot. Record the incident and reopen M3. Never edit or disable any pre-existing protection.

See GitHub's [ruleset API](https://docs.github.com/en/rest/repos/rules#create-a-repository-ruleset) and [required check troubleshooting](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/troubleshooting-required-status-checks).
