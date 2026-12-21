"""Assemble only reviewed Git objects in a new isolated directory. Never merge branches."""
from __future__ import annotations

import json
from importlib.metadata import version
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
QA = "BASIL/verification"
EXPECTED = {
    "brca_endpoint", "brca_inventory", "brca_research_audit", "brca_loader",
    "brca_loader_combined", "brca_loader_integrity",
    "brca_loader_provisional", "brca_splitting", "brca_preprocessing", "brca_baselines",
    "brca_evaluation", "brca_model_integration", "brca_model_provenance", "p0_gate", "p0_storage", "p0_legacy",
    "p0_interop", "p0_final_gate", "entrypoint_contract", "build_dashboard",
}


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def check_environment():
    if sys.version_info[:3] != (3, 14, 8) or sys.platform not in {"linux", "win32"}:
        raise ValueError("require the reviewed Python 3.14.8 Linux or Windows environment")
    lock = git("show", "HEAD:" + QA + "/requirements.txt").decode()
    for line in lock.splitlines():
        pin, _, marker = line.partition(" ; ")
        if marker and marker != ('platform_system == "Linux"' if sys.platform == "linux"
                                 else 'platform_system == "Windows"'):
            continue
        name, expected = pin.split("==")
        if version(name) != expected:
            raise ValueError(f"dependency drift for {name}, expected {expected}")
    print("PASS pinned interpreter and distribution versions", flush=True)


# The reviewed #524 tree only adds governance docs, rules and their validator/tests.
# It is a shared baseline only on branches which actually contain this exact commit.
GOVERNANCE = "c29347ed81eded09c958b183931fb6f0495f5772"


def ownership_base(base, revision):
    if git("merge-base", base, revision).decode().strip() != base:
        raise ValueError("candidate base mismatch")
    if git("merge-base", base, GOVERNANCE).decode().strip() != base:
        raise ValueError("unreviewed governance baseline")
    if git("merge-base", GOVERNANCE, revision).decode().strip() == GOVERNANCE:
        return GOVERNANCE
    return base


def assemble(directory):
    spec = json.loads(git("show", "HEAD:" + QA + "/candidate.json"))
    if spec != json.loads((ROOT / QA / "candidate.json").read_text(encoding="utf8")):
        raise ValueError("commit reviewed candidate pins before verifying HEAD")
    if list(spec["tracks"]) != ["A", "B", "C"]:
        raise ValueError("missing or out-of-order candidate")
    base = spec["base"]
    refs = spec["tracks"]
    for sha in [base, *refs.values()]:
        if not re.fullmatch("[a-f0-9]{40}", sha) or git("rev-parse", "--verify", sha+"^{commit}").decode().strip() != sha:
            raise ValueError("unavailable or invalid revision")
    print("Integration", git("rev-parse", "HEAD").decode().strip(), "tracks", refs, flush=True)
    owners = set(git("diff", "--name-only", ownership_base(base, "HEAD"), "HEAD", "--", "BASIL")
                 .decode().splitlines())
    assigned = {}
    for track, sha in refs.items():
        baseline = ownership_base(base, sha)
        print(f"{track} ownership baseline {baseline}", flush=True)
        changed = git("diff", "--no-renames", "--name-status", baseline, sha, "--", "BASIL").decode()
        for line in changed.splitlines():
            status, path = line.split("\t")
            if status not in ("A", "M") or path in owners or path in assigned:
                raise ValueError("review deleted, overlapping or conflicting candidate files")
            assigned[path] = sha
    # No checkout of other agents' worktrees. Omit data, secrets and unrelated fixtures.
    selected = []
    for ref in ["HEAD", *refs.values()]:
        for row in git("ls-tree", "-r", ref, "--", "BASIL").decode().splitlines():
            meta, path = row.split("\t")
            mode, kind, blob = meta.split()
            if assigned.get(path, "HEAD") != ref:
                continue
            if not (path.startswith(("BASIL/src/", "BASIL/scripts/", "BASIL/tests/", QA + "/"))
                    and path.endswith((".py", ".yaml"))
                    or path in {"BASIL/experiments/brca/" + name for name in (
                        "endpoint.schema.json", "endpoint.validation.schema.json", "precision_worksheet.json",
                        "provenance.json", "synthetic.json")}
                    or path in {"BASIL/docker/entrypoint.sh", "BASIL/docker/Dockerfile",
                                "BASIL/.dockerignore", "BASIL/docker-compose.yml"}):
                continue
            if (kind != "blob" or mode not in ("100644", "100755") or ".." in Path(path).parts
                    or not re.fullmatch(r"BASIL/[a-zA-Z0-9_.\-/]+", path)):
                raise ValueError("invalid candidate path or mode")
            selected.append((blob, directory / path))
    # Read only the reviewed object IDs. Confirm each response and its framing.
    from io import BytesIO
    request = "".join(blob + "\n" for blob, _ in selected).encode("ascii")
    objects = BytesIO(subprocess.check_output(["git", "cat-file", "--batch"], cwd=ROOT, input=request))
    for blob, target in selected:
        oid, kind, size = objects.readline().decode("ascii").split()
        data = objects.read(int(size))
        if (oid != blob or kind != "blob" or len(data) != int(size)
                or objects.read(1) != b"\n"):
            raise ValueError("invalid Git object response")
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("xb") as output:
            output.write(data)
    if objects.read(1):
        raise ValueError("unexpected candidate content")
    print("Assembled", len(selected), "source and contract files", flush=True)


def check_results(xml, modules):
    cases = ET.parse(xml).findall(".//testcase")
    actual = {part for case in cases for part in case.get("classname", "").split(".")}
    if not cases or any(c.find(tag) is not None for c in cases
                        for tag in ("skipped", "failure", "error")) or not modules <= actual:
        raise ValueError("skipped, failed or absent mandatory tests")
    if not any(c.get("name") == "test_synthetic_replay" and
               "test_brca_model_integration" in c.get("classname", "").split(".") for c in cases):
        raise ValueError("cross-track replay missing")


def main():
    if not __debug__ or sys.argv[1:]:
        raise SystemExit("run without optimization or arguments")
    check_environment()
    subprocess.run([sys.executable, "-m", "pip", "check"], check=True)
    with TemporaryDirectory(prefix="basil-p0-") as tmp:
        work = Path(tmp)
        assemble(work)
        env = {k: os.environ[k] for k in ("SYSTEMROOT", "WINDIR", "PATH", "LANG", "LC_ALL")
               if k in os.environ}
        env.update(HOME=tmp, USERPROFILE=tmp, TMPDIR=tmp, TEMP=tmp, TMP=tmp,
                   PYTHONIOENCODING="utf-8", PYTHONNOUSERSITE="1", PYTEST_DISABLE_PLUGIN_AUTOLOAD="1",
                   OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1")
        def run(*args):
            return subprocess.run([sys.executable, "-B", *args], env=env, cwd=work).returncode

        modules = {"test_" + name for name in EXPECTED}
        modules.update(p.stem for pat in ("test_p0_*.py", "test_brca_*.py")
                       for p in (work / "BASIL/tests").glob(pat)
                       if p.stem != "test_brca_longitudinal_matching")
        tests = [f"BASIL/tests/{name}.py" for name in sorted(modules)]
        if run("-m", "compileall", "-q", "BASIL/src", "BASIL/scripts", "BASIL/tests", QA):
            raise SystemExit("compilation failed")
        failed = run("-m", "pytest", "-q", "--tb=short", "--maxfail=3",
                     "-p", "BASIL.verification.required_suite", "--junitxml=checks.xml", *tests)
        if not failed:
            check_results(work / "checks.xml", modules)
        results = {}
        for probe in ("boundaries", "companion", "interop", "alignment", "replay"):
            results[probe] = run(f"{QA}/{probe}.py")
        print("P0 synthetic QA exit codes", results, flush=True)
        if failed or any(results.values()):
            raise SystemExit("P0 acceptance blocked. Inspect the failed modules and independent checks.")


if __name__ == "__main__":
    main()
