# Synthetic graph verification

Development checks only. No patient data, model fitting or scientific evidence. See [prior art](GRAPH_PRIOR_ART.md) and [aggregate counts](graph_audit.csv).

## Reproduce

Use Python 3.14.8 with NumPy 2.5.5 and R 4.4.1 with BiRewire 3.38.0 (Bioconductor 3.20) and its dependencies. Set BASIL06_R to the extra R library directory if needed. Save the [public function](https://raw.githubusercontent.com/compbiomed-unito/Pathway_Randomization/f1dc2f466f11d390d527bcab780997212fc85685/Randomization_Function.py) unchanged outside the repository. Review before execution. The Python driver checks SHA-256 f995d8ceb81224efa7f430e7165d80dcabc4f286593c1501ea05ae425bf53d77 before executing it. Keep [the R helper](graph_audit.R) beside [the driver](graph_audit.py).

From the repository root with Rscript on PATH in PowerShell, replace the source path below. Capture binary stdout directly to avoid shell encoding changes.

~~~powershell
$env:LC_ALL='C'
$env:PYTHONIOENCODING='utf-8'
.venv/Scripts/python.exe -c "import subprocess,sys,pathlib; pathlib.Path('replay.csv').write_bytes(subprocess.check_output([sys.executable,'BASIL/docs/scholarship/literature/graph_audit.py',sys.argv[1],sys.argv[2]]))" "C:\path\to\Randomization_Function.py" "$((Get-Command Rscript.exe).Source)"
~~~

## Reading the counts

Each row covers seeds 0 through 127, each restarted twice from the same literal binary fixture. All 5,888 draw pairs matched exactly. Counts ending in ok describe draws preserving the named property or matching the replay. Both requires every gene row sum and every pathway column sum. Unchanged counts exact returns to input. Distinct counts unique outputs. Mean retained averages the fraction of input edges still present, undefined on empty input.

The four upstream modes shuffle within columns, within rows, globally or to floor(half the cells) occupied. On the uneven fixture neither one-sided mode preserved the opposite margin in any draw. On the triangle, column mode happened to preserve both 25 times out of 128. A single matching draw cannot establish an invariant.

The independent switch control proposes two distinct occupied edges and rejects occupied cross positions, counting rejections toward budgets of 1, 10 or 50 times the original edge count E. BiRewire uses max.iter of 10E with exact disabled on four nondegenerate inputs including the rigid staircase. Empty and full cases test Python only. Budgets do not imply equal successful moves.

All switch and BiRewire draws preserved both margins. Each covered all six enumerated triangle states. BiRewire produced 128 distinct uneven graphs, 12 with isolates and one rigid graph. Nested rigid neighborhoods force the original matrix. For example the full first row and column are forced, and removing them leaves a smaller staircase. High retention or exact replay alone cannot demonstrate mixing, uniformity, independent samples or utility. These checks do not reproduce paper experiments or certify a BASIL implementation.
