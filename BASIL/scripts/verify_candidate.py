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
    "p0_successor_pins", "p0_r12_chronology", "brca_a2_boundaries", "brca_loader_acceptance",
    "brca_loader_policy", "brca_loader_specimen", "brca_splitting_acceptance",
    "brca_loader_readiness", "brca_preprocessing_readiness", "brca_splitting_readiness",
    "p0_ab_boundaries", "p0_bc_boundaries",
    "brca_endpoint", "brca_inventory", "brca_research_audit", "brca_loader",
    "brca_loader_combined", "brca_loader_integrity",
    "brca_loader_provisional", "brca_splitting", "brca_preprocessing", "brca_baselines",
    "brca_evaluation", "brca_model_integration", "brca_model_provenance", "p0_gate", "p0_storage", "p0_legacy",
    "p0_interop", "p0_final_gate", "p0_candidate_identity", "p0_a1_replay", "entrypoint_contract", "build_dashboard",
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


CONTRACTS = dict.fromkeys(("endpoint", "provenance", "archive", "fold", "evaluation"), "1.0.0")
CONTRACTS.update(c_replay="1.1.0", completion="c-completion/1")
# The authorized assembly inputs are independent of the caller's manifest.
SUCCESSOR_BASE = "717af58fa2c43d03a6e8129c94346f6261687b8e"
A_INTERIM = "8e5eaaf08e2309382a770c6679c8d82f35be424c"
B_INTERIM = "d2bfbd69131d0af70b4b50d2b992335d5497f425"
B_SECOND = "bdf8a471039bd59116c85256e8f80052b7d0c398"
C_INTERIM = "8215e13e96b886fb89fa713398c9fd1894c6ff27"
SUCCESSORS = {
    "A": "91b32d907a7bd8d6cd1a81f7066266af57871867",
    "B": "fe5153375735153256537a76686ff59d6fb51071",
    "C": "4d5c2669ff91eef4761f534090111ca7a6929b5e",
}
REVIEWED_REVISIONS = {
    "main": "fbc09cf79fa6f9ffd9e3459f69f633a21451ec5a",
    "controls": "5c6b81519bf0f48afb8a463e8e0880eea12999f0",
    "base": "04c56753d59aca772ce1c71de789efb01d35f948",
    "governance": "c29347ed81eded09c958b183931fb6f0495f5772",
    "tracks": dict(SUCCESSORS),
}
CONTRACT_FILES = {"BASIL/experiments/brca/" + name for name in (
    "endpoint.md", "endpoint.schema.json", "endpoint.validation.schema.json", "precision_worksheet.json",
    "provenance.json", "synthetic.json")}
DOCKER_FILES = {"BASIL/docker/entrypoint.sh", "BASIL/docker/Dockerfile",
                "BASIL/.dockerignore", "BASIL/docker-compose.yml"}


def validate_manifest(spec):
    """Reject drift before using any manifest value in Git commands."""
    if (not isinstance(spec, dict) or set(spec) != {*REVIEWED_REVISIONS, "schema", "contracts"}
            or spec["schema"] != "basil-integration/2"
            or not isinstance(spec["tracks"], dict) or list(spec["tracks"]) != ["A", "B", "C"]
            or spec["contracts"] != CONTRACTS):
        raise ValueError("unreviewed candidate tracks or contract versions")
    pins = [spec["main"], spec["controls"], spec["base"], spec["governance"], *spec["tracks"].values()]
    if (any(not isinstance(pin, str) or not re.fullmatch("[a-f0-9]{40}", pin) for pin in pins)
            or len(set(pins)) != len(pins)):
        raise ValueError("invalid or duplicate candidate revision")


def candidate_path_owned(path, head_blob, peer_blob):
    """Only admit pinned executable inputs, without masking downstream divergence."""
    if (not peer_blob or not re.fullmatch(r"BASIL/[a-zA-Z0-9_.\-/]+", path)
            or any(not part or part.startswith(".") for part in path.split("/"))):
        return False
    permitted = path in CONTRACT_FILES or (
        path.startswith(("BASIL/src/", "BASIL/scripts/", "BASIL/tests/"))
        and path.endswith((".py", ".yaml")))
    return permitted and (head_blob is None or head_blob == peer_blob)


def unique_fields(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate candidate field")
        result[key] = value
    return result


C_POLICY = "BASIL/tests/fixtures/brca_c/a2_v1_policy.json"
A_ENDPOINT = "BASIL/experiments/brca/endpoint.schema.json"


def check_policy(a_tree, c_tree):
    # The standalone C tests carry a copy. The combined replay reads only A.
    endpoint = a_tree.get(A_ENDPOINT)
    if not endpoint or c_tree.get(C_POLICY) != endpoint:
        raise ValueError("standalone C policy differs from the reviewed A endpoint")


def assign_peer(changed, sha, owners, assigned, head_entries, peer_entries, documents=None, *, policy_copy=False):
    for line in changed.splitlines():
        status, path = line.split("\t")
        if policy_copy and path == C_POLICY and status in ("A", "M"):
            if path in owners and head_entries.get(path) != peer_entries.get(path):
                raise ValueError("changed standalone C policy in integration")
            continue
        # Governance records never enter the assembly or confer authority.
        if path.startswith("BASIL/docs/agents/") and path.endswith(".md"):
            continue
        if path.endswith(".md") and path not in CONTRACT_FILES and path.startswith((
                "BASIL/docs/", "BASIL/experiments/brca/")):
            if documents is None or path in documents:
                raise ValueError("review overlapping peer documentation")
            documents.add(path)
            continue
        if path in assigned or status not in ("A", "M"):
            raise ValueError("review deleted or overlapping candidate files")
        peer = peer_entries.get(path)
        if path in owners and path not in head_entries:
            raise ValueError("peer input removed in integration")
        if not candidate_path_owned(path, head_entries.get(path) if path in owners else None, peer):
            raise ValueError("unreviewed or divergent candidate input: " + path)
        assigned[path] = sha


def tree_entries(revision):
    entries = {}
    for row in git("ls-tree", "-r", revision, "--", "BASIL").decode().splitlines():
        meta, path = row.split("\t")
        entries[path] = meta
    return entries


def ownership_base(base, revision):
    if git("merge-base", base, revision).decode().strip() != base:
        raise ValueError("candidate base mismatch")
    if git("merge-base", base, GOVERNANCE).decode().strip() != base:
        raise ValueError("unreviewed governance baseline")
    if git("merge-base", GOVERNANCE, revision).decode().strip() == GOVERNANCE:
        return GOVERNANCE
    return base


# Only the reviewed #519 checkpoint merge inherits the newer main tree.
# This is not a general rule for later descendants or for other owners.
A_CHECKPOINT = "9cce3e6dd25daee856235e51484beb0041553807"
A_PREVIOUS = "c64326d63dfc06e4159bded1ce9c6f2ec29d7204"
A_SHARED_MAIN = "1883acf66b355422d7a782e024d2c946668e93ea"


def peer_ownership_base(track, revision, baseline):
    """Exclude inherited main changes only for the independently compared A merge."""
    if track != "A" or revision != A_CHECKPOINT:
        return baseline
    parents = git("show", "-s", "--format=%P", revision).decode().split()
    if baseline != GOVERNANCE or parents != [A_PREVIOUS, A_SHARED_MAIN]:
        raise ValueError("unexpected A checkpoint parents or governance baseline")
    return A_SHARED_MAIN


# The A recovery branch starts from main *after* B and C landed. Inheriting
# their files does not grant A ownership. Check the correction parent as well as the complete recovery delta.
A_RECOVERY_BASE = "1ed142a128df182ca0daec5a51eeb42b797e0f13"
A_RECOVERY_PARENT = "abb09009d72a1e7a171857365fd17c45d2f7d3a9"
A_RECOVERY = "9aa79615fac5a21e0a1edcc88379a4e1fab69ccf"


B_CHECKPOINT = "4472be7c426c5d558656b3f75d020d0ad28c324a"
B_PROBE_BASE = "13b9dc3c31ba4c635976abb182bb73326e0e2390"
B_PROBE = "45733ec0a79fd0c9116429bd5f4ba286f30a656d"
B_NEW_TESTS = {
    "BASIL/tests/test_brca_loader_readiness.py",
    "BASIL/tests/test_brca_splitting_readiness.py",
    "BASIL/tests/test_brca_preprocessing_readiness.py",
}
C_CHECKPOINT = "4ceba33d43ea62dffefa6e5de96f33f7e5ad4478"
C_REPLAY_BASE = "30cd37443b58d1d5abb86eb2a3080ea2c175ad7b"
C_REPLAY = "f4e1d569a6756f944e326c7b441f17be4c56b50b"


def changes_since(base, tip):
    return git("diff", "--no-renames", "--name-status", base, tip, "--", "BASIL").decode()


def recovery_changes(revision, baseline, track="A"):
    """Map a reviewed successor to its own changes, excluding inherited peers."""
    if baseline != GOVERNANCE:
        raise ValueError("unreviewed recovery baseline")
    if (track, revision) == ("A", A_RECOVERY):
        checkpoint, parent = A_CHECKPOINT, A_RECOVERY_BASE
        start = peer_ownership_base(track, checkpoint, baseline)
    elif (track, revision) == ("B", B_PROBE):
        checkpoint, parent, start = B_CHECKPOINT, B_PROBE_BASE, GOVERNANCE
    elif (track, revision) == ("C", C_REPLAY):
        checkpoint, parent, start = C_CHECKPOINT, C_REPLAY_BASE, GOVERNANCE
    else:
        raise ValueError("unreviewed recovery revision")
    parents = git("show", "-s", "--format=%P", revision).decode().split()
    ancestor = git("merge-base", checkpoint, parent).decode().strip()
    if track == "A":
        if parents != [A_RECOVERY_PARENT]:
            raise ValueError("unexpected A correction ancestry")
        parents = git("show", "-s", "--format=%P", A_RECOVERY_PARENT).decode().split()
    if parents != [parent] or ancestor != checkpoint:
        raise ValueError("unexpected recovery ancestry")
    original = dict(parse_delta(changes_since(start, checkpoint)))
    inherited = tree_entries(parent)
    old = tree_entries(checkpoint)
    if any(old.get(p) != inherited.get(p) for p in original):
        raise ValueError("peer files changed before recovery revision")
    for path, status in parse_delta(changes_since(parent, revision)):
        new_b_test = (track == "B" and path in B_NEW_TESTS and status == "A"
                      and path not in inherited)
        if (path not in original and not new_b_test
                and (track, path) != ("A", "BASIL/docs/data/brca_recovery.md")):
            raise ValueError("unexpected peer recovery path")
        original.setdefault(path, status)
    return "".join(f"{status}\t{path}\n" for path, status in original.items())


def parse_delta(changes):
    for line in changes.splitlines():
        status, path = line.split("\t")
        if status not in ("A", "M"):
            raise ValueError("unexpected peer recovery change")
        yield path, status


def ownership_checks(owners, head, peer, changed, landed, recovery, checkpoint=A_CHECKPOINT):
    """Only the exact landed checkpoint blobs may yield to a pending recovery pin."""
    if landed:
        return owners | peer.keys()
    if not recovery:
        return owners
    if git("merge-base", checkpoint, "HEAD").decode().strip() != checkpoint:
        raise ValueError("recovery requires landed checkpoint")
    original = tree_entries(checkpoint)
    inherited = set()
    for path, _ in parse_delta(changed):
        if path not in original:
            continue
        if path not in head:
            raise ValueError("missing inherited peer checkpoint file")
        if head[path] == original[path]:
            inherited.add(path)
        elif head[path] != peer.get(path):
            raise ValueError("divergent peer checkpoint file")
    return owners - inherited


# Only these deltas may extend the previously landed ownership sets.
SUCCESSOR_PATHS = {
    "A": {
        "BASIL/docs/data/brca_B1_upstream.md": "A",
        "BASIL/docs/data/brca_feature_register.md": "M",
        "BASIL/experiments/brca/A2_FLOW.md": "A",
        "BASIL/experiments/brca/A2_READINESS.md": "A",
        "BASIL/experiments/brca/endpoint.md": "M",
        "BASIL/src/data/adapters/brca/endpoint.py": "M",
        "BASIL/tests/test_brca_a2_boundaries.py": "A",
        "BASIL/tests/test_brca_research_audit.py": "M"
    },
    "B": {
        "BASIL/docs/research/BRCA_DATA_CONTRACT.md": "M",
        "BASIL/docs/research/BRCA_DATA_PIPELINE.md": "M",
        "BASIL/src/data/adapters/brca/b_provenance.py": "M",
        "BASIL/src/data/adapters/brca/provisional.py": "M",
        "BASIL/src/data/adapters/brca/research_loader.py": "M",
        "BASIL/src/data/adapters/brca/retrospective.py": "M",
        "BASIL/src/data/splitting/brca.py": "M",
        "BASIL/tests/test_brca_loader_acceptance.py": "A",
        "BASIL/tests/test_brca_loader_combined.py": "M",
        "BASIL/tests/test_brca_loader_policy.py": "A",
        "BASIL/tests/test_brca_loader_specimen.py": "A",
        "BASIL/tests/test_brca_splitting_acceptance.py": "A"
    },
    "C": {
        "BASIL/docs/research/BRCA_MODEL_CONTRACT.md": "M",
        "BASIL/src/evaluation/brca.py": "M",
        "BASIL/src/models/brca_baselines.py": "M",
        "BASIL/src/models/brca_bridge.py": "M",
        "BASIL/tests/test_brca_baselines.py": "M",
        "BASIL/tests/test_brca_evaluation.py": "M",
        "BASIL/tests/test_brca_model_integration.py": "M"
    }
}


def successor_changes(track, revision, baseline):
    """Carry over only proven peer ownership, never the full shared main tree."""
    if track not in SUCCESSORS or revision != SUCCESSORS[track] or baseline != GOVERNANCE:
        raise ValueError("unreviewed successor")
    previous = {"A": A_RECOVERY, "B": B_PROBE, "C": C_REPLAY}[track]
    for parent, tip in ((previous, SUCCESSOR_BASE), (SUCCESSOR_BASE, revision)):
        if git("merge-base", parent, tip).decode().strip() != parent:
            raise ValueError("unexpected successor ancestry")
    original = dict(parse_delta(recovery_changes(previous, baseline, track)))
    old, base = tree_entries(previous), tree_entries(SUCCESSOR_BASE)
    if any(p not in old or old[p] != base.get(p) for p in original):
        raise ValueError("divergent historical owner input")
    changes = list(parse_delta(changes_since(SUCCESSOR_BASE, revision)))
    if len(changes) != len(SUCCESSOR_PATHS[track]) or dict(changes) != SUCCESSOR_PATHS[track]:
        raise ValueError("unexpected successor delta")
    for path, status in changes:
        if (status == "M" and path not in original) or (status == "A" and path in base):
            raise ValueError("successor outside historical ownership")
        original.setdefault(path, status)
    return "".join(f"{status}\t{path}\n" for path, status in original.items())


def verify_revisions(spec):
    """Reject substituted commits, including another valid-looking branch tip."""
    validate_manifest(spec)
    if any(spec[key] != expected for key, expected in REVIEWED_REVISIONS.items()):
        raise ValueError("unreviewed source revision")
    # Historical recoveries and reviewed successors have distinct parent rules.
    overlays = {("A", A_RECOVERY): A_RECOVERY_BASE, ("B", B_PROBE): B_PROBE_BASE}
    required = {key: spec[key] for key in ("main", "controls", "base", "governance")}
    for track, pin in spec["tracks"].items():
        if SUCCESSORS.get(track) == pin:
            interim = {"A": [A_INTERIM], "B": [B_SECOND, B_INTERIM], "C": [C_INTERIM]}
            chain = [pin, *interim[track], SUCCESSOR_BASE]
            for child, parent in zip(chain[:-1], chain[1:], strict=True):
                if git("show", "-s", "--format=%P", child).decode().split() != [parent]:
                    raise ValueError("unexpected successor parent")
            required[track] = SUCCESSOR_BASE
        else:
            required[track] = overlays.get((track, pin), pin)
    for key, parent in required.items():
        if git("merge-base", parent, "HEAD").decode().strip() != parent:
            raise ValueError("integration lacks reviewed " + key)


def assemble(directory):
    spec = json.loads(git("show", "HEAD:" + QA + "/candidate.json"), object_pairs_hook=unique_fields)
    verify_revisions(spec)
    if spec["governance"] != GOVERNANCE:
        raise ValueError("unreviewed governance pin")
    local = json.loads((ROOT / QA / "candidate.json").read_text(encoding="utf8"),
                       object_pairs_hook=unique_fields)
    validate_manifest(local)
    if spec != local:
        raise ValueError("commit reviewed candidate pins before verifying HEAD")
    base = spec["base"]
    refs = spec["tracks"]
    if ownership_base(base, "HEAD") != GOVERNANCE:
        raise ValueError("integration lacks adopted continuity baseline")
    for sha in [base, *refs.values()]:
        if not re.fullmatch("[a-f0-9]{40}", sha) or git("rev-parse", "--verify", sha+"^{commit}").decode().strip() != sha:
            raise ValueError("unavailable or invalid revision")
    print("Integration", git("rev-parse", "HEAD").decode().strip(), "tracks", refs, flush=True)
    owners = set(git("diff", "--no-renames", "--name-only", ownership_base(base, "HEAD"), "HEAD", "--", "BASIL")
                 .decode().splitlines())
    trees = {ref: tree_entries(ref) for ref in ["HEAD", *refs.values()]}
    check_policy(trees[refs["A"]], trees[refs["C"]])
    assigned = {}
    documents = set()
    for track, sha in refs.items():
        baseline = peer_ownership_base(track, sha, ownership_base(base, sha))
        print(f"{track} ownership baseline {baseline}", flush=True)
        recovery = (track, sha) in {("A", A_RECOVERY), ("B", B_PROBE), ("C", C_REPLAY)}
        successor = SUCCESSORS.get(track) == sha
        if successor:
            changed = successor_changes(track, sha, baseline)
        else:
            changed = recovery_changes(sha, baseline, track) if recovery else changes_since(baseline, sha)
        # Once a pin lands, deletion of a peer addition can disappear from the
        # baseline-to-HEAD diff. Check the complete pinned tree in that case.
        landed = git("merge-base", sha, "HEAD").decode().strip() == sha
        checkpoint = SUCCESSOR_BASE if successor else {
            "A": A_CHECKPOINT, "B": B_CHECKPOINT, "C": C_CHECKPOINT,
        }[track]
        touched = ownership_checks(owners, trees["HEAD"], trees[sha], changed, landed,
                                   recovery or successor, checkpoint)
        assign_peer(changed, sha, touched, assigned, trees["HEAD"], trees[sha], documents,
                    policy_copy=track == "C")
    if assigned.get(A_ENDPOINT) != refs["A"]:
        raise ValueError("missing reviewed A endpoint")
    # No checkout of other agents' worktrees. Omit data, secrets and unrelated fixtures.
    selected = []
    for ref in ["HEAD", *refs.values()]:
        for path, meta in trees[ref].items():
            mode, kind, blob = meta.split()
            if assigned.get(path, "HEAD") != ref:
                continue
            if not (candidate_path_owned(path, None, meta) or path in DOCKER_FILES
                    or path.startswith(QA + "/") and path.endswith(".py")):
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
    if not any(c.get("name") == "test_r12_complete_upstream_binding" and
               "test_p0_r12_chronology" in c.get("classname", "").split(".") for c in cases):
        raise ValueError("combined R12 evidence missing")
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
        for probe in ("boundaries", "companion", "interop", "alignment", "replay", "receipt_origin"):
            results[probe] = run(f"{QA}/{probe}.py")
        print("P0 synthetic QA exit codes", results, flush=True)
        if failed or any(results.values()):
            raise SystemExit("P0 acceptance blocked. Inspect the failed modules and independent checks.")


if __name__ == "__main__":
    main()
