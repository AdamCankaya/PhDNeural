# A2 participant flow · blank reporting template

**No data or results.** All symbols are unfilled placeholders. Do not populate without authorization. Keep participant decisions, intermediate intersections, specimen identities and sparse strata private. Disclosure review must consider differences, totals and complementary cells across all reports.

## Provenance header

Record release, snapshot and listing fingerprints, audit parent, acquisition and verification software revisions, endpoint and eligibility policy versions, selection order, timing and preservation rules, reviewer, date, authorization reference and disclosure status. Separate original and independent records. Never substitute a synthetic parent for a source receipt.

## Preconditions

1. Reconcile requested, received and verified files, pages and dictionaries. Reconcile unique case IDs and complete participant barcodes bijectively. Require an unambiguous file → aliquot → sample → case path. A corrupt or contradictory source, conflicting duplicate, missing required artifact or invalid parent halts the run. Do not count these as ordinary clinical exclusions.
2. Record file, aliquot, specimen and person totals separately. Count participants with repeated qualifying links and excess links as different measures. A valid repeated specimen contributes no extra participant. Rank qualifying links once as specified on the [card](endpoint.md), independently of labels. Do not substitute a later-ranked candidate after a failure.
3. Start with all reconciled project participants. The [implemented flow](../../src/data/adapters/brca/feasibility.py) assigns one first failure or eligible decision per person. Keep the analysis of overlapping reasons separate.

| First decision | Removed | Remaining | Meaning |
|---|---|---|---|
| Reconciled starting roster | — | P | One row per participant |
| no_eligible_specimen | S | P − S | No qualifying linked primary under current tissue and preservation rules |
| ambiguous_or_missing_index | D | previous − D | No single qualifying index primary on the diagnosis clock |
| prior_treatment_or_unknown | H | previous − H | Prior treatment is not explicitly No |
| timing_conflict | T | previous − T | Offsets fail type, sign or order rules |
| unsupported_or_missing_edition | E | previous − E | Edition is absent or outside the approved comparison proposal |
| unknown_n | U | previous − U | Missing or unmapped pathologic N |
| eligible | — | Q | One selected assay and one mapped outcome per retained person |

Require nonnegative integers, monotone remainders and **P = S + D + H + T + E + U + Q**. Require **Q = pN0 total + pN1-3 total = distinct eligible participants = selected eligible assay rows**. Reconcile participant identity sets as well as totals. A flagged missing timestamp is not itself a timing conflict under this proposal. Track missing procurement, receipt and treatment starts, same-day ties and explicit Unknown preservation as overlapping annotations.

## Independent reconciliation

Keep the owner order above intact. For the second, diagnosis-first check, apply the same index definition, then prior status, edition and N, then the independently selected specimen and joint timing screen. Only apply a test when its required inputs exist. Preserve the same starting roster and ranking, never use a label to choose a sample. Store each order's first failures and a private cross-tabulation. First-failure counts can move. Final eligible identities, selected specimens, labels and class totals must agree exactly. Stop and investigate any mismatch. The second order is a proposed reviewer procedure, not an executed replay.

Before any split, report class support and uncertainty again under each authorized eligibility change. Record whether changed participants or changed specimen identities invalidate downstream evidence. Never carry forward old allocations, preprocessing, fitted state or formerly proposed precision by default.
