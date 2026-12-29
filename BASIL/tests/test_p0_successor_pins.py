"""Synthetic regression tests for A/B/C successor pin reconciliation."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest


SCRIPT = Path(__file__).parents[1] / "scripts" / "verify_candidate.py"
SPEC = importlib.util.spec_from_file_location("basil_verify_successor_tests", SCRIPT)
assert SPEC is not None and SPEC.loader is not None
VERIFY = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VERIFY)

EXPECTED_SUCCESSOR_PATHS = {
    "A": {
        "BASIL/docs/data/brca_B1_upstream.md": "A",
        "BASIL/docs/data/brca_feature_register.md": "M",
        "BASIL/experiments/brca/A2_FLOW.md": "A",
        "BASIL/experiments/brca/A2_READINESS.md": "A",
        "BASIL/experiments/brca/endpoint.md": "M",
        "BASIL/src/data/adapters/brca/endpoint.py": "M",
        "BASIL/tests/test_brca_a2_boundaries.py": "A",
        "BASIL/tests/test_brca_research_audit.py": "M",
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
        "BASIL/tests/test_brca_splitting_acceptance.py": "A",
    },
    "C": {
        "BASIL/docs/research/BRCA_MODEL_CONTRACT.md": "M",
        "BASIL/src/evaluation/brca.py": "M",
        "BASIL/src/models/brca_baselines.py": "M",
        "BASIL/src/models/brca_bridge.py": "M",
        "BASIL/tests/test_brca_baselines.py": "M",
        "BASIL/tests/test_brca_evaluation.py": "M",
        "BASIL/tests/test_brca_model_integration.py": "M",
    },
}


def install_fake_git(
    monkeypatch: pytest.MonkeyPatch,
    track: str,
    *,
    changes: str | None = None,
    old_tree: dict[str, str] | None = None,
    base_tree: dict[str, str] | None = None,
    bad_ancestry: tuple[str, str] | None = None,
) -> None:
    """Install fabricated history, tree metadata and exact candidate deltas."""
    previous = {
        "A": VERIFY.A_RECOVERY,
        "B": VERIFY.B_PROBE,
        "C": VERIFY.C_REPLAY,
    }[track]
    successor = VERIFY.SUCCESSORS[track]
    m_paths = {
        path for path, status in VERIFY.SUCCESSOR_PATHS[track].items()
        if status == "M"
    }
    m_paths.add("BASIL/src/data/adapters/brca/historical.py")
    historical = "".join(f"M\t{path}\n" for path in sorted(m_paths))
    original = {
        path: f"100644 blob {index:040x}" for index, path in enumerate(sorted(m_paths), 1)
    }
    old_tree = original if old_tree is None else {**original, **old_tree}
    if base_tree is None:
        base_tree = dict(old_tree)
    elif base_tree:
        base_tree = {**original, **base_tree}
    expected_delta = changes
    if expected_delta is None:
        expected_delta = "".join(
            f"{status}\t{path}\n"
            for path, status in VERIFY.SUCCESSOR_PATHS[track].items()
        )

    def recovery_changes(revision: str, baseline: str, requested_track: str) -> str:
        assert (revision, baseline, requested_track) == (
            previous,
            VERIFY.GOVERNANCE,
            track,
        )
        return historical

    def tree_entries(revision: str) -> dict[str, str]:
        assert revision in (previous, VERIFY.SUCCESSOR_BASE)
        return old_tree if revision == previous else base_tree

    def changes_since(base: str, revision: str) -> str:
        assert (base, revision) == (VERIFY.SUCCESSOR_BASE, successor)
        return expected_delta

    def git(*args: str) -> bytes:
        assert args[0] == "merge-base"
        pair = (args[1], args[2])
        if pair == (previous, VERIFY.SUCCESSOR_BASE):
            answer = bad_ancestry[0] if bad_ancestry else previous
        elif pair == (VERIFY.SUCCESSOR_BASE, successor):
            answer = bad_ancestry[1] if bad_ancestry else VERIFY.SUCCESSOR_BASE
        else:
            pytest.fail(f"unexpected ancestry query {args!r}")
        return f"{answer}\n".encode()

    monkeypatch.setattr(VERIFY, "recovery_changes", recovery_changes)
    monkeypatch.setattr(VERIFY, "tree_entries", tree_entries)
    monkeypatch.setattr(VERIFY, "changes_since", changes_since)
    monkeypatch.setattr(VERIFY, "git", git)


@pytest.mark.parametrize("track", ["A", "B", "C"])
def test_successor_accepts_complete_reviewed_delta(
    monkeypatch: pytest.MonkeyPatch, track: str
) -> None:
    install_fake_git(monkeypatch, track)

    result = VERIFY.successor_changes(track, VERIFY.SUCCESSORS[track], VERIFY.GOVERNANCE)
    rows = dict(VERIFY.parse_delta(result))
    assert rows.pop("BASIL/src/data/adapters/brca/historical.py") == "M"
    assert VERIFY.SUCCESSOR_PATHS[track] == EXPECTED_SUCCESSOR_PATHS[track]
    assert rows == EXPECTED_SUCCESSOR_PATHS[track]


@pytest.mark.parametrize("track", ["A", "B", "C"])
def test_successor_rejects_inherited_owner_drift(
    monkeypatch: pytest.MonkeyPatch, track: str
) -> None:
    path = next(path for path, status in VERIFY.SUCCESSOR_PATHS[track].items() if status == "M")
    install_fake_git(
        monkeypatch,
        track,
        old_tree={path: "100644 blob " + "a" * 40},
        base_tree={path: "100644 blob " + "b" * 40},
    )

    with pytest.raises(ValueError, match="historical owner input"):
        VERIFY.successor_changes(track, VERIFY.SUCCESSORS[track], VERIFY.GOVERNANCE)


@pytest.mark.parametrize("track", ["A", "B", "C"])
def test_successor_rejects_missing_historical_owner_path(
    monkeypatch: pytest.MonkeyPatch, track: str
) -> None:
    path = next(path for path, status in VERIFY.SUCCESSOR_PATHS[track].items() if status == "M")
    tree = {path: "100644 blob " + "a" * 40}
    install_fake_git(monkeypatch, track, old_tree=tree, base_tree={})

    with pytest.raises(ValueError, match="historical owner input"):
        VERIFY.successor_changes(track, VERIFY.SUCCESSORS[track], VERIFY.GOVERNANCE)


@pytest.mark.parametrize("track", ["A", "B", "C"])
@pytest.mark.parametrize(
    "delta",
    [
        "A\tBASIL/src/data/adapters/brca/other_agent.py\n",
        "D\tBASIL/src/data/adapters/brca/provisional.py\n",
        "R100\tBASIL/src/data/adapters/brca/old.py\tBASIL/src/data/adapters/brca/new.py\n",
        "M\tBASIL/src/data/adapters/brca/provisional.py\nA\tBASIL/tests/not_reviewed.py\n",
    ],
)
def test_successor_rejects_unexpected_paths_statuses_and_deletions(
    monkeypatch: pytest.MonkeyPatch, track: str, delta: str
) -> None:
    install_fake_git(monkeypatch, track, changes=delta)

    with pytest.raises(ValueError):
        VERIFY.successor_changes(track, VERIFY.SUCCESSORS[track], VERIFY.GOVERNANCE)


@pytest.mark.parametrize("track", ["A", "B", "C"])
def test_successor_rejects_substituted_revision_or_baseline(
    monkeypatch: pytest.MonkeyPatch, track: str
) -> None:
    install_fake_git(monkeypatch, track)

    with pytest.raises(ValueError, match="unreviewed successor"):
        VERIFY.successor_changes(track, "0" * 40, VERIFY.GOVERNANCE)
    with pytest.raises(ValueError, match="unreviewed successor"):
        VERIFY.successor_changes(track, VERIFY.SUCCESSORS[track], "1" * 40)


@pytest.mark.parametrize("track", ["A", "B", "C"])
@pytest.mark.parametrize("failed_query", [0, 1])
def test_successor_requires_both_explicit_ancestry_edges(
    monkeypatch: pytest.MonkeyPatch, track: str, failed_query: int
) -> None:
    bad = ["bad", "bad"]
    bad[failed_query] = "0" * 40
    install_fake_git(monkeypatch, track, bad_ancestry=(bad[0], bad[1]))

    with pytest.raises(ValueError, match="unexpected successor ancestry"):
        VERIFY.successor_changes(track, VERIFY.SUCCESSORS[track], VERIFY.GOVERNANCE)

@pytest.mark.parametrize(
    "bad", [None, *VERIFY.SUCCESSORS.values(), VERIFY.A_INTERIM, VERIFY.B_INTERIM, VERIFY.B_SECOND, VERIFY.C_INTERIM]
)
def test_parent_chain(monkeypatch, bad):
    parents = {
        VERIFY.SUCCESSORS["A"]: VERIFY.A_INTERIM,
        VERIFY.A_INTERIM: VERIFY.SUCCESSOR_BASE,
        VERIFY.SUCCESSORS["B"]: VERIFY.B_SECOND,
        VERIFY.B_SECOND: VERIFY.B_INTERIM,
        VERIFY.B_INTERIM: VERIFY.SUCCESSOR_BASE,
        VERIFY.SUCCESSORS["C"]: VERIFY.C_INTERIM,
        VERIFY.C_INTERIM: VERIFY.SUCCESSOR_BASE,
    }
    spec = dict(VERIFY.REVIEWED_REVISIONS, schema="basil-integration/2", contracts=VERIFY.CONTRACTS)

    def fake(*args):
        if args[0] == "show":
            return ("0" * 40 if args[-1] == bad else parents[args[-1]]).encode()
        assert args[0] == "merge-base" and args[2] == "HEAD"
        return args[1].encode()

    monkeypatch.setattr(VERIFY, "git", fake)
    if bad:
        with pytest.raises(ValueError, match="unexpected successor parent"):
            VERIFY.verify_revisions(spec)
    else:
        VERIFY.verify_revisions(spec)
@pytest.mark.parametrize("track", ["A", "B", "C"])
def test_successor_rejects_missing_expected_path(
    monkeypatch: pytest.MonkeyPatch, track: str
) -> None:
    expected = VERIFY.SUCCESSOR_PATHS[track]
    path = next(iter(expected))
    delta = "".join(
        f"{status}\t{candidate}\n"
        for candidate, status in expected.items()
        if candidate != path
    )
    install_fake_git(monkeypatch, track, changes=delta)

    with pytest.raises(ValueError, match="unexpected successor delta"):
        VERIFY.successor_changes(track, VERIFY.SUCCESSORS[track], VERIFY.GOVERNANCE)

@pytest.mark.parametrize("track", ["A", "B", "C"])
def test_successor_rejects_extra_path_even_with_expected_paths(
    monkeypatch: pytest.MonkeyPatch, track: str
) -> None:
    delta = "".join(
        f"{status}\t{path}\n"
        for path, status in VERIFY.SUCCESSOR_PATHS[track].items()
    ) + "M\tBASIL/tests/unrelated_inherited_change.py\n"
    install_fake_git(monkeypatch, track, changes=delta)

    with pytest.raises(ValueError, match="unexpected successor delta"):
        VERIFY.successor_changes(track, VERIFY.SUCCESSORS[track], VERIFY.GOVERNANCE)


@pytest.mark.parametrize("track", ["A", "B", "C"])
def test_successor_rejects_wrong_status_for_expected_path(
    monkeypatch: pytest.MonkeyPatch, track: str
) -> None:
    expected = dict(EXPECTED_SUCCESSOR_PATHS[track])
    path = next(iter(expected))
    expected[path] = "M" if expected[path] == "A" else "A"
    delta = "".join(f"{status}\t{candidate}\n" for candidate, status in expected.items())
    install_fake_git(monkeypatch, track, changes=delta)

    with pytest.raises(ValueError, match="unexpected successor delta"):
        VERIFY.successor_changes(track, VERIFY.SUCCESSORS[track], VERIFY.GOVERNANCE)
