# A2 to B2 · Independent synthetic checks for review

29 December 2026 · Atlas · Provisional supplement to [#594](https://github.com/AdamCankaya/PhDNeural/pull/594#issuecomment-8177041916). Read with [the analysis plan](STATISTICAL_ANALYSIS_PLAN.md) and [B1 inputs](../../docs/data/brca_B1_upstream.md). No new cohort estimates or assignments. Neither internal test success nor an adversarial review authorizes use of the data.

## R12 · Preserve the index specimen or refuse

The proposed question is retrospective nodal characterization at archived expression readout. The dated loader answers a different timing question. Never translate receipt into procurement, infer pretreatment from missing dates or let the label choose a specimen. The pathologist and investigator still need to approve the diagnosis, timing, prior-treatment and preservation rules, including unknowns and same-day order. Keep the exact edition and label boundaries in [the checklist](A2_READINESS.md). A rejected proposal requires new eligibility review before any split.

[Atlas's test](../../tests/test_brca_a2_chronology.py) independently builds the complete two-row candidate set for each verified artificial example. A chooses the smallest eligible sample, aliquot and file UUID tuple before timing checks. Both orderings must yield the same decision.

| Synthetic offsets from diagnosis | Expected result |
|---|---|
| UUIDs 3/4/5 procured day 4, UUIDs 6/7/8 day 2, receipt day 6, treatment day 9 | Select day 4. B must preserve all five identities, timing, class, vector, full candidate parent and decision fingerprint. |
| Same candidates with treatment day 3 | Day 2 passes alone. A rejects the participant, B refuses projection. No replacement. |
| Change the unselected specimen, treatment history, membership or upstream decision | Refuse a substituted parent or decision even if the chosen UUID is unchanged. |
| Assign one aliquot to two samples | Refuse at linkage in both input orders. |

The parent is a digest of the ordered linked candidates including the nested diagnosis. B reconstructs the expected fixture independently of the submitted digest. This binds the supplied **synthetic** candidate set. It cannot demonstrate that a research manifest contains every source file, establish treatment absence or distinguish undated clinical events. R8 independent source reconciliation and authorized lineage verification remain open.

### Reproduction

Run from this supplement's clean root with the project environment. Ordinary Atlas pytest verifies A decisions and ancestry. With the older standalone B module it requires refusal of the new scenario. Only the explicit combined command below exercises the full A/B assertions and fails if the required B capability is absent.

```powershell
.\.venv\Scripts\python.exe -m pytest -q --tb=short --maxfail=3 BASIL/tests/test_brca_a2_chronology.py BASIL/tests/test_brca_a2_support.py BASIL/tests/test_brca_a2_estimands.py
```

For Sentinel's independent check, use a fresh disposable directory and the following exact Git objects. This scoped test composition uses no integration manifest, admission decision or change to candidate pins. All three commits must already be available locally. Preserve the outputs privately and verify the supplement SHA before reuse.

```powershell
$a = '91b32d907a7bd8d6cd1a81f7066266af57871867'
$b = 'fe5153375735153256537a76686ff59d6fb51071'
$root = New-Item -ItemType Directory -Path (Join-Path $env:TEMP ([guid]::NewGuid()))
$test = 'BASIL/tests/test_brca_a2_chronology.py'
git archive --format=tar --output="$root/a.tar" $a BASIL/src BASIL/scripts BASIL/tests BASIL/experiments/brca
if ($LASTEXITCODE) { throw 'A inputs absent' }
git archive --format=tar --output="$root/b.tar" $b BASIL/src/data/adapters/brca/b_provenance.py BASIL/src/data/adapters/brca/provisional.py BASIL/src/data/adapters/brca/research_loader.py BASIL/src/data/adapters/brca/retrospective.py BASIL/src/data/splitting/brca.py
if ($LASTEXITCODE) { throw 'B inputs absent' }
$checks = '4caa3268dfa06f21761d3e6f51df3a5896abbcfb'
git archive --format=tar --output="$root/checks.tar" $checks $test BASIL/tests/test_brca_a2_support.py
if ($LASTEXITCODE) { throw 'Atlas test inputs absent' }
foreach ($archive in 'a.tar','b.tar','checks.tar') {
    tar -xf "$root/$archive" -C $root
    if ($LASTEXITCODE) { throw 'Fixture extraction failed' }
}
# Use only the extracted test revisions.
.\.venv\Scripts\python.exe -I -B "$root/$test"
if ($LASTEXITCODE) { throw 'R12 combined check failed' }
```

Require the synthetic success message and exit zero. No C modules, partition generation or fitting are invoked by this probe. A change to any input needs fresh review and independent verification on the intended pins.

## R13 · Support is a planning constraint

For each class separately, reserve ceil(n/5) on paper. With d remaining and z = 1.96, the worst-case [Wilson](https://doi.org/10.1080/01621459.1927.10502953) recall half-width at 0.5 is z / (2√(d + z²)). It falls from approximately 0.10010 at 92 to 0.09959 at 93. This criterion says nothing about paired AUROC power. [Reference checks](../../tests/test_brca_a2_support.py) use the existing worksheet and fabricated boundaries.

| Smaller class n | Reserved | Development | Largest feasible K under unrestricted balanced allocation |
|---:|---:|---:|---|
| 116 | 24 | 92 | Stop even if individual folds pass |
| 117 | 24 | 93 | 4 |
| 124 | 25 | 99 | 4 |
| 125 | 25 | 100 | 5 |

Require both class floors, at least 20 per class per validation fold, both classes in each training complement and one indivisible group per participant. Site or other grouping constraints can invalidate the arithmetic. Recheck every proposed allocation after exclusions. Do not silently reduce K, retry seeds or change the reserve. Any eligibility, source, policy or grouping change invalidates prior evidence. Ada must verify actual group feasibility and Sentinel must reproduce the allocation policy before acceptance. No real holdout exists by virtue of this worksheet. [Sage’s review](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8177618512) distinguishes the four-fold C fixture from the named A2 policy. Ada and Max still need to verify the named policy through the B-to-C boundary.

Atlas also checked Ada's proposal function against independent arithmetic for 500 fabricated count combinations. To repeat with the same temporary tree (no participant records or partitions), run:

```powershell
$env:PYTHONIOENCODING='utf-8'
@'
import sys
from pathlib import Path
sys.path[:0] = [str(Path(sys.argv[1]) / "BASIL"), str(Path(sys.argv[1]) / "BASIL/tests")]
from src.data.splitting.brca import a2_proposal
from test_brca_a2_support import class_plan
for n in range(1, 251):
    expected = class_plan(n)["folds"]
    for a, b in [(n, 251), (251, n)]:
        try:
            s = a2_proposal({"pN0": a, "pN1-3": b}, seed=71)
        except ValueError as error:
            assert expected is None and "no feasible" in str(error)
        else:
            assert (s.folds, s.min_pooled, s.min_valid, s.test_fraction, s.allocation) == (
                expected, 93, 20, 0.2, "ceil_per_class")
print("SYNTHETIC ONLY: 500 R13 proposals passed")
'@ | .\.venv\Scripts\python.exe -I -B - "$root"
if ($LASTEXITCODE) { throw 'R13 proposal mismatch' }
```

## R19 and R20 · Decisions before fitting

[Arithmetic examples](../../tests/test_brca_a2_estimands.py) reproduce [Sage's fabricated contrasts and missing-draw masks](https://github.com/AdamCankaya/PhDNeural/issues/520#issuecomment-8177059236). They provide expected values for Max and Sentinel, without exercising the production evaluator. The [draft analysis plan](STATISTICAL_ANALYSIS_PLAN.md) defines the paired estimands and refusal rules.

| Owner | Pending decision | Alternative and consequence |
|---|---|---|
| Investigator and statistical reviewer | Approve the reserve, class floors and predeclared K policy. | A different precision target or grouping requires a new worksheet before assignment. |
| Sage and investigator | Prespecify pooled P as primary and within-fit W as descriptive per fixed seed, with abstention on conflicts. | A within-fit primary changes the estimand and requires a revised plan before scores. |
| Statistical reviewer and investigator | Review paired intervals, joint minimum, conditional interpretation, multiplicity and reporting limits. | A refitting-based inference target requires a separate validated design. |
| Max and Sentinel | Check exact comparisons before rounding, refusal on incomplete predictions and joint valid counts per seed and metric. | Withhold unsupported intervals and comparisons. Independent evidence is still required. |

No scientific, clinical, institutional or release decision is recorded here. Keep the endpoint provisional and research disabled.
