"""Fabricated-input tests for the P0 candidate manifest and path identity."""

from __future__ import annotations

import copy
import importlib.util
from pathlib import Path

import pytest


SCRIPT = Path(__file__).parents[1] / "scripts" / "verify_candidate.py"
SPEC = importlib.util.spec_from_file_location("basil_verify_candidate", SCRIPT)
assert SPEC is not None and SPEC.loader is not None
VERIFY = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VERIFY)


def manifest() -> dict[str, object]:
    """Return an independently fabricated, structurally valid manifest."""
    return {
        "schema": "basil-integration/2",
        "main": "1" * 40,
        "controls": "2" * 40,
        "base": "a" * 40,
        "tracks": {"A": "b" * 40, "B": "c" * 40, "C": "d" * 40},
        "contracts": {
            "endpoint": "1.0.0",
            "provenance": "1.0.0",
            "archive": "1.0.0",
            "fold": "1.0.0",
            "evaluation": "1.0.0",
            "c_replay": "1.1.0",
            "completion": "c-completion/1",
        },
        "governance": "e" * 40,
    }


def test_valid_manifest_is_accepted() -> None:
    VERIFY.validate_manifest(manifest())


@pytest.mark.parametrize(
    "mutation",
    [
        lambda value: value.update(extra="x"),
        lambda value: value.update(schema="basil-integration/1"),
        lambda value: value["contracts"].update(c_replay="1.0.0"),
        lambda value: value["contracts"].update(completion="c-completion/0"),
        lambda value: value.update(controls=value["main"]),
        lambda value: value.pop("governance"),
        lambda value: value.update(base=""),
        lambda value: value.update(base="a" * 39),
        lambda value: value.update(base="A" * 40),
        lambda value: value.update(base="g" * 40),
        lambda value: value.update(tracks={"A": "b" * 40, "B": "c" * 40}),
        lambda value: value.update(
            tracks={"A": "b" * 40, "B": "c" * 40, "C": "c" * 40}
        ),
        lambda value: value.update(tracks={"A": "b" * 40, "B": "c" * 40, "C": "d" * 40, "D": "f" * 40}),
        lambda value: value.update(contracts={"endpoint": "1.0.0"}),
        lambda value: value.update(
            contracts={
                "endpoint": "1.0.0",
                "provenance": "1.0.0",
                "archive": "1.0.0",
                "fold": "1.0.0",
                "evaluation": "2.0.0",
            }
        ),
        lambda value: value.update(contracts={**value["contracts"], "archive": 1.0}),
        lambda value: value.update(tracks=["b" * 40, "c" * 40, "d" * 40]),
        lambda value: value.update(governance="e" * 41),
    ],
)
def test_invalid_manifest_is_rejected(mutation) -> None:
    value = copy.deepcopy(manifest())
    mutation(value)
    with pytest.raises(ValueError):
        VERIFY.validate_manifest(value)


@pytest.mark.parametrize(
    ("path", "head_blob", "peer_blob", "expected"),
    [
        ("BASIL/src/brca_feature.py", "same", "same", True),
        ("BASIL/src/brca_feature.py", None, "peer-only", True),
        ("BASIL/src/brca_feature.py", "head-version", "peer-version", False),
        ("README.md", None, None, False),
        ("BASIL/docs/agents/agent_03/ROLE.md", None, None, False),
        ("BASIL/.env", None, None, False),
        (".env", None, None, False),
        ("BASIL/data/fixture.json", None, None, False),
    ],
)
def test_candidate_path_ownership(path, head_blob, peer_blob, expected) -> None:
    assert VERIFY.candidate_path_owned(path, head_blob, peer_blob) is expected

def test_duplicate_metadata_is_not_last_writer_wins():
    with pytest.raises(ValueError):
        VERIFY.unique_fields([("tracks", {}), ("tracks", {})])


def test_integrated_peer_must_match_reviewed_content_and_mode():
    path = "BASIL/src/brca_feature.py"
    tree = {path: "100644 blob pinned"}
    change = "M\t" + path
    assigned = {}
    VERIFY.assign_peer(change, "A", {path}, assigned, tree, tree)
    assert assigned == {path: "A"}
    for other in ({}, {path: "100644 blob other"}, {path: "100755 blob pinned"}):
        with pytest.raises(ValueError):
            VERIFY.assign_peer(change, "A", {path}, {}, other, tree)
    with pytest.raises(ValueError):
        VERIFY.assign_peer(change, "B", {path}, assigned, tree, tree)
    with pytest.raises(ValueError):
        VERIFY.assign_peer("D\t" + path, "A", set(), {}, {}, {})
    for forbidden in ("BASIL/src/../private.py", "BASIL/src/.private.py", "BASIL/data/raw.py"):
        with pytest.raises(ValueError):
            VERIFY.assign_peer("A\t" + forbidden, "A", set(), {}, {}, {forbidden: "file"})


def test_duplicate_metadata_in_committed_manifest_rejected(monkeypatch, tmp_path):
    monkeypatch.setattr(VERIFY, "git", lambda *args: b'{"tracks": {}, "tracks": {}}')
    with pytest.raises(ValueError, match="duplicate"):
        VERIFY.assemble(tmp_path)


def test_documentation_overlap_without_assembling_document_contents():
    docs, assigned = set(), {}
    change = "M\tBASIL/docs/research/contract.md"
    VERIFY.assign_peer(change, "A", set(), assigned, {}, {}, docs)
    assert not assigned
    with pytest.raises(ValueError, match="overlapping peer documentation"):
        VERIFY.assign_peer(change, "B", set(), assigned, {}, {}, docs)
    with pytest.raises(ValueError):
        VERIFY.assign_peer("A\tBASIL/docs/research/script.py", "C", set(), assigned, {}, {}, docs)


def test_standalone_policy_cannot_override_the_authoritative_endpoint():
    a = {VERIFY.A_ENDPOINT: "reviewed"}
    c = {VERIFY.C_POLICY: "reviewed"}
    VERIFY.check_policy(a, c)
    for wrong in ({}, {VERIFY.C_POLICY: "unreviewed"}):
        with pytest.raises(ValueError):
            VERIFY.check_policy(a, wrong)
    change = "A\t" + VERIFY.C_POLICY
    assigned = {}
    VERIFY.assign_peer(change, "C", set(), assigned, {}, c, policy_copy=True)
    assert not assigned
    with pytest.raises(ValueError):
        VERIFY.assign_peer(change, "C", set(c), {}, {VERIFY.C_POLICY: "other"}, c, policy_copy=True)
    with pytest.raises(ValueError):
        VERIFY.assign_peer(change, "B", set(), {}, {}, c)


def test_reviewed_checkpoint_excludes_only_the_a_merge_parent(monkeypatch):
    def parents(*args):
        assert args == ("show", "-s", "--format=%P", VERIFY.A_CHECKPOINT)
        return f"{VERIFY.A_PREVIOUS} {VERIFY.A_SHARED_MAIN}\n".encode()

    monkeypatch.setattr(VERIFY, "git", parents)
    assert VERIFY.peer_ownership_base("A", VERIFY.A_CHECKPOINT, VERIFY.GOVERNANCE) == VERIFY.A_SHARED_MAIN
    with pytest.raises(ValueError, match="governance baseline"):
        VERIFY.peer_ownership_base("A", VERIFY.A_CHECKPOINT, "a" * 40)


@pytest.mark.parametrize("track,revision", [
    ("A", VERIFY.A_PREVIOUS), ("A", "d" * 40), ("B", VERIFY.A_CHECKPOINT),
    ("C", VERIFY.A_CHECKPOINT),
])
def test_no_shared_baseline_exception_for_another_candidate(track, revision, monkeypatch):
    monkeypatch.setattr(VERIFY, "git", lambda *args: pytest.fail("unexpected parent exception"))
    assert VERIFY.peer_ownership_base(track, revision, VERIFY.GOVERNANCE) == VERIFY.GOVERNANCE


@pytest.mark.parametrize("parents", [
    [], [VERIFY.A_PREVIOUS], [VERIFY.A_SHARED_MAIN, VERIFY.A_PREVIOUS],
    ["b" * 40, VERIFY.A_SHARED_MAIN], [VERIFY.A_PREVIOUS, "c" * 40],
    [VERIFY.A_PREVIOUS, VERIFY.A_SHARED_MAIN, "d" * 40],
])
def test_checkpoint_rejects_wrong_parentage(monkeypatch, parents):
    monkeypatch.setattr(VERIFY, "git", lambda *args: " ".join(parents).encode())
    with pytest.raises(ValueError, match="checkpoint parents"):
        VERIFY.peer_ownership_base("A", VERIFY.A_CHECKPOINT, VERIFY.GOVERNANCE)


def test_recovery_binds_a_without_claiming_integrated_peers(monkeypatch):
    a = "BASIL/src/data/adapters/brca/inventory.py"
    b = "BASIL/src/other.py"
    note = "BASIL/docs/data/brca_recovery.md"
    monkeypatch.setattr(VERIFY, "git", lambda *args: (
        (VERIFY.A_RECOVERY_PARENT if args[-1] == VERIFY.A_RECOVERY else VERIFY.A_RECOVERY_BASE)
        if args[0] == "show" else VERIFY.A_CHECKPOINT).encode())
    monkeypatch.setattr(VERIFY, "peer_ownership_base", lambda *args: VERIFY.A_SHARED_MAIN)
    monkeypatch.setattr(VERIFY, "tree_entries", lambda ref: {a: "original", b: ref})
    monkeypatch.setattr(VERIFY, "changes_since", lambda base, tip: (
        f"A\t{a}\n" if tip == VERIFY.A_CHECKPOINT else f"M\t{a}\nA\t{note}\n"))
    changes = VERIFY.recovery_changes(VERIFY.A_RECOVERY, VERIFY.GOVERNANCE)
    assert changes == f"A\t{a}\nA\t{note}\n"
    with pytest.raises(ValueError, match="unreviewed"):
        VERIFY.recovery_changes("a" * 40, VERIFY.GOVERNANCE)
    monkeypatch.setattr(VERIFY, "tree_entries", lambda ref: {a: ref})
    with pytest.raises(ValueError, match="changed before"):
        VERIFY.recovery_changes(VERIFY.A_RECOVERY, VERIFY.GOVERNANCE)
    monkeypatch.setattr(VERIFY, "git", lambda *args: b"unexpected")
    with pytest.raises(ValueError, match="ancestry"):
        VERIFY.recovery_changes(VERIFY.A_RECOVERY, VERIFY.GOVERNANCE)


def test_recovery_rejects_deletion():
    with pytest.raises(ValueError, match="unexpected peer recovery change"):
        list(VERIFY.parse_delta("D\tBASIL/src/data/adapters/brca/inventory.py"))


@pytest.mark.parametrize("checkpoint,path", [
    (VERIFY.A_CHECKPOINT, "BASIL/src/data/adapters/brca/inventory.py"),
    (VERIFY.C_CHECKPOINT, "BASIL/src/evaluation/brca.py"),
])
def test_inherited_and_landed_ownership(monkeypatch, checkpoint, path):
    delta = "A\t" + path
    peer = {path: "proposed"}
    monkeypatch.setattr(VERIFY, "tree_entries", lambda ref: {path: "original"})
    monkeypatch.setattr(VERIFY, "git", lambda *args: checkpoint.encode())
    def checks(*args):
        return VERIFY.ownership_checks(*args, checkpoint=checkpoint)

    assert checks({path}, {path: "original"}, peer, delta, False, True) == set()
    assert checks({path}, peer, peer, delta, False, True) == {path}
    assert checks(set(), {}, peer, delta, True, True) == {path}
    with pytest.raises(ValueError, match="missing inherited"):
        checks(set(), {}, peer, delta, False, True)
    with pytest.raises(ValueError, match="divergent"):
        checks({path}, {path: "foreign"}, peer, delta, False, True)
    with pytest.raises(ValueError, match="overlapping"):
        VERIFY.assign_peer(delta, "A", set(), {path: "B"}, {}, peer)


def test_endpoint_card_is_pinned_and_other_markdown_is_excluded():
    card = "BASIL/experiments/brca/endpoint.md"
    assert VERIFY.candidate_path_owned(card, None, "card")
    assert not VERIFY.candidate_path_owned(card, "stale", "card")
    assert not VERIFY.candidate_path_owned("BASIL/docs/data/brca_recovery.md", None, "note")
    assigned = {}
    VERIFY.assign_peer("A\t" + card, "A", set(), assigned, {}, {card: "card"})
    assert assigned == {card: "A"}


def test_replay_extension_cannot_acquire_inherited_a_or_b(monkeypatch):
    owned = "BASIL/src/evaluation/brca.py"
    monkeypatch.setattr(VERIFY, "git", lambda *args: (
        VERIFY.C_REPLAY_BASE if args[0] == "show" else VERIFY.C_CHECKPOINT).encode())
    monkeypatch.setattr(VERIFY, "tree_entries", lambda ref: {owned: "same"})
    monkeypatch.setattr(VERIFY, "changes_since", lambda base, tip: (
        f"A\t{owned}" if tip == VERIFY.C_CHECKPOINT else "M\tBASIL/src/data/unrelated.py"))
    with pytest.raises(ValueError, match="unexpected peer recovery path"):
        VERIFY.recovery_changes(VERIFY.C_REPLAY, VERIFY.GOVERNANCE, "C")
    with pytest.raises(ValueError, match="unreviewed"):
        VERIFY.recovery_changes(VERIFY.C_REPLAY, VERIFY.GOVERNANCE, "A")


@pytest.mark.parametrize("field", ("main", "controls", "base", "governance", "A", "B", "C"))
def test_revision_substitution_denied_before_checkout(field, monkeypatch):
    import copy

    policy = manifest()
    reviewed = {k: copy.deepcopy(policy[k]) for k in VERIFY.REVIEWED_REVISIONS}
    monkeypatch.setattr(VERIFY, "REVIEWED_REVISIONS", reviewed)
    monkeypatch.setattr(VERIFY, "git", lambda *args: pytest.fail("untrusted commit reached Git"))
    (policy["tracks"] if field in ("A", "B", "C") else policy)[field] = "9" * 40
    with pytest.raises(ValueError, match="unreviewed source"):
        VERIFY.verify_revisions(policy)


@pytest.mark.parametrize("missing", ("main", "controls", "base", "governance", "A", "B", "C", None))
def test_both_integration_ancestors_required(missing, monkeypatch):
    policy = manifest()
    reviewed = {k: policy[k] for k in VERIFY.REVIEWED_REVISIONS}
    monkeypatch.setattr(VERIFY, "REVIEWED_REVISIONS", reviewed)

    def merge_base(command, parent, head):
        assert (command, head) == ("merge-base", "HEAD")
        return ("9" * 40 if parent == policy.get(missing, policy["tracks"].get(missing)) else parent).encode()

    monkeypatch.setattr(VERIFY, "git", merge_base)
    if missing:
        with pytest.raises(ValueError, match="integration lacks reviewed " + missing):
            VERIFY.verify_revisions(policy)
    else:
        VERIFY.verify_revisions(policy)


@pytest.mark.parametrize("track,pin,parent", [
    ("A", VERIFY.A_RECOVERY, VERIFY.A_RECOVERY_BASE),
    ("B", VERIFY.B_PROBE, VERIFY.B_PROBE_BASE),
])
def test_reviewed_overlay_requires_its_landed_parent(monkeypatch, track, pin, parent):
    policy = manifest()
    policy["tracks"][track] = pin
    monkeypatch.setattr(VERIFY, "REVIEWED_REVISIONS", {k: policy[k] for k in VERIFY.REVIEWED_REVISIONS})
    checked = []

    def inspect(command, value, head):
        assert (command, head) == ("merge-base", "HEAD")
        checked.append(value)
        return value.encode()

    monkeypatch.setattr(VERIFY, "git", inspect)
    VERIFY.verify_revisions(policy)
    assert parent in checked and pin not in checked
    monkeypatch.setattr(VERIFY, "git", lambda _, value, head: ("0"*40 if value == parent else value).encode())
    with pytest.raises(ValueError, match="integration lacks reviewed " + track):
        VERIFY.verify_revisions(policy)


def test_b_delta_only_adds_named_new_probes(monkeypatch):
    test = "BASIL/tests/test_brca_loader_readiness.py"
    original = "BASIL/src/data/clinical_time.py"
    monkeypatch.setattr(VERIFY, "git", lambda *args: (
        VERIFY.B_PROBE_BASE if args[0] == "show" else VERIFY.B_CHECKPOINT).encode())
    monkeypatch.setattr(VERIFY, "tree_entries", lambda ref: {original: "same"})

    def check(delta):
        monkeypatch.setattr(VERIFY, "changes_since", lambda base, tip: (
            f"A\t{original}" if tip == VERIFY.B_CHECKPOINT else delta))
        return VERIFY.recovery_changes(VERIFY.B_PROBE, VERIFY.GOVERNANCE, "B")

    assert test in check("A\t" + test)
    for delta in ("M\t" + test, "A\tBASIL/tests/unrelated.py", "M\tBASIL/src/evaluation/brca.py"):
        with pytest.raises(ValueError, match="unexpected peer recovery path"):
            check(delta)


def test_receipt_patch_parent_must_itself_descend_from_recovery_base(monkeypatch):
    def fake_git(*args):
        if args[0] == "merge-base":
            return VERIFY.A_CHECKPOINT.encode()
        if args[-1] == VERIFY.A_CHECKPOINT:
            return f"{VERIFY.A_PREVIOUS} {VERIFY.A_SHARED_MAIN}".encode()
        if args[-1] == VERIFY.A_RECOVERY:
            return VERIFY.A_RECOVERY_PARENT.encode()
        assert args[-1] == VERIFY.A_RECOVERY_PARENT
        return b"unexpected"

    monkeypatch.setattr(VERIFY, "git", fake_git)
    with pytest.raises(ValueError, match="ancestry"):
        VERIFY.recovery_changes(VERIFY.A_RECOVERY, VERIFY.GOVERNANCE)
