"""Read-only public #519 contract checks with fabricated literals and aggregate counts.

Run from the repository root with the pinned Git object available. No dataset inputs.
"""
import json
from math import ceil, sqrt
from pathlib import Path
import runpy
import subprocess
from tempfile import TemporaryDirectory

PIN = "9cce3e6dd25daee856235e51484beb0041553807"
PREVIOUS = "c64326d63dfc06e4159bded1ce9c6f2ec29d7204"
EXPERIMENT = "BASIL/experiments/brca/"
MODULE = "BASIL/src/data/adapters/brca/endpoint.py"


def blob(revision, path):
    return subprocess.check_output(["git", "show", revision + ":" + path])


def require(condition, name):
    if not condition:
        raise AssertionError(name)


def rejected(fn, *args):
    try:
        fn(*args)
    except ValueError:
        return
    raise AssertionError("expected refusal of fabricated input")


def verify_labels(api):
    negative = ("N0", "N0 (i-)", "N0 (i+)", "N0 (mol+)")
    positive = ("N1", "N1mi", "N1a", "N1b", "N1c", "N2", "N2a", "N2b",
                "N3", "N3a", "N3b", "N3c")
    expected = {code: "pN0" for code in negative}
    expected.update({code: "pN1-3" for code in positive})
    spec = api["SPEC"]
    require(spec["label_mapping"] == expected, "exact whitelist")
    require(spec["class_labels"] == ["pN0", "pN1-3"], "class order")
    require(spec["positive_class"] == "pN1-3", "positive class")
    require(spec["research_training_allowed"] is False, "training denial")
    for code, label in expected.items():
        require(api["nodal_label"](code, "7th") == label, "label")
    for code in (None, "", "NX", "N0 (mol-)", "N1MIC", "N1mi ", "N0/N1",
                 "cN0", "ypN1", "pN1", "N4", "Unknown", ["N1"]):
        rejected(api["nodal_label"], code, "7th")
    for edition in ("6th", "8th", "", None):
        rejected(api["nodal_label"], "N1", edition)
    api["feature_fields"](["tpm_unstranded"])
    for extra in ("ajcc_pathologic_n", "days_to_death", "site", "gene_id", "tpm_unstranded"):
        rejected(api["feature_fields"], ["tpm_unstranded", extra])
    rejected(api["validate_contract"], dict(spec, research_training_allowed=True))


def verify_counts(sheet):
    require(sheet["class_order"] == ["pN0", "pN1-3"], "worksheet order")
    threshold = ceil((1.96 / (2 * .10))**2 - 1.96**2)
    require(sheet["minimum_development_count"] == threshold == 93, "pooled floor")
    require(sheet["minimum_per_validation_fold"] == 20, "fold floor")
    for pct in (100, 90, 75, 60):
        row = sheet["baseline" if pct == 100 else f"retain_{pct}_percent"]
        eligible = [n * pct // 100 for n in (192, 209)]
        development = [4 * n // 5 for n in eligible]
        reserve = [n - k for n, k in zip(eligible, development)]
        largest = min(5, min(development) // 20) if min(development) >= threshold else None
        require(row["eligible"] == eligible and row["test"] == reserve, "retention or reserve")
        require(row["development"] == development and row["largest_k"] == largest, "support")
        bounds = ([[n // largest, ceil(n / largest)] for n in development]
                  if largest is not None else None)
        require(row["validation"] == bounds, "fold bounds")
        for key, counts in (("pooled_half_width", development), ("test_half_width", reserve)):
            # Wilson half-width evaluated at p = .5 before simplification.
            widths = [1.96 * sqrt(.25 / n + 1.96**2 / (4 * n**2)) / (1 + 1.96**2 / n)
                      for n in counts]
            require(row[key] == [round(v, 4) for v in widths], "Wilson widths")


def main():
    # Only materialize the reviewed pure label helper and its two pinned public schemas.
    with TemporaryDirectory() as folder:
        for name in (MODULE, EXPERIMENT + "endpoint.schema.json",
                     EXPERIMENT + "endpoint.validation.schema.json"):
            target = Path(folder) / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(blob(PIN, name))
        verify_labels(runpy.run_path(str(Path(folder) / MODULE)))
    verify_counts(json.loads(blob(PIN, EXPERIMENT + "precision_worksheet.json")))
    for name in ("endpoint.md", "endpoint.schema.json", "feasibility.md",
                 "precision_worksheet.json", "STATISTICAL_ANALYSIS_PLAN.md",
                 "A2_SCIENTIFIC_REVIEW.md", "SOURCE_BINDING.md"):
        require(blob(PIN, EXPERIMENT + name) == blob(PREVIOUS, EXPERIMENT + name), name)
    print("PASS: 16 accepted codes, 17 label/edition refusals, feature and training guards,")
    print("four aggregate scenarios and seven unchanged public #519 documents.")


if __name__ == "__main__":
    main()
