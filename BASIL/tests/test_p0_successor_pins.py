"""Synthetic regression tests for A/B successor pin reconciliation."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest


SCRIPT = Path(__file__).parents[1] / "scripts" / "verify_candidate.py"
SPEC = importlib.util.spec_from_file_location("basil_verify_successor_tests", SCRIPT)
assert SPEC is not None and SPEC.loader is not None
VERIFY = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VERIFY)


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
    previous = {"A": VERIFY.A_RECOVERY, "B": VERIFY.B_PROBE}[track]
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


@pytest.mark.parametrize("track", ["A", "B"])
def test_successor_accepts_complete_reviewed_delta(
    monkeypatch: pytest.MonkeyPatch, track: str
) -> None:
    install_fake_git(monkeypatch, track)

    result = VERIFY.successor_changes(track, VERIFY.SUCCESSORS[track], VERIFY.GOVERNANCE)
    rows = dict(VERIFY.parse_delta(result))
    assert rows.pop("BASIL/src/data/adapters/brca/historical.py") == "M"
    assert rows == VERIFY.SUCCESSOR_PATHS[track]


@pytest.mark.parametrize("track", ["A", "B"])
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


@pytest.mark.parametrize("track", ["A", "B"])
def test_successor_rejects_missing_historical_owner_path(
    monkeypatch: pytest.MonkeyPatch, track: str
) -> None:
    path = next(path for path, status in VERIFY.SUCCESSOR_PATHS[track].items() if status == "M")
    tree = {path: "100644 blob " + "a" * 40}
    install_fake_git(monkeypatch, track, old_tree=tree, base_tree={})

    with pytest.raises(ValueError, match="historical owner input"):
        VERIFY.successor_changes(track, VERIFY.SUCCESSORS[track], VERIFY.GOVERNANCE)


@pytest.mark.parametrize("track", ["A", "B"])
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


@pytest.mark.parametrize("track", ["A", "B"])
def test_successor_rejects_substituted_revision_or_baseline(
    monkeypatch: pytest.MonkeyPatch, track: str
) -> None:
    install_fake_git(monkeypatch, track)

    with pytest.raises(ValueError, match="unreviewed successor"):
        VERIFY.successor_changes(track, "0" * 40, VERIFY.GOVERNANCE)
    with pytest.raises(ValueError, match="unreviewed successor"):
        VERIFY.successor_changes(track, VERIFY.SUCCESSORS[track], "1" * 40)


@pytest.mark.parametrize("track", ["A", "B"])
@pytest.mark.parametrize("failed_query", [0, 1])
def test_successor_requires_both_explicit_ancestry_edges(
    monkeypatch: pytest.MonkeyPatch, track: str, failed_query: int
) -> None:
    bad = ["bad", "bad"]
    bad[failed_query] = "0" * 40
    install_fake_git(monkeypatch, track, bad_ancestry=(bad[0], bad[1]))

    with pytest.raises(ValueError, match="unexpected successor ancestry"):
        VERIFY.successor_changes(track, VERIFY.SUCCESSORS[track], VERIFY.GOVERNANCE)

@pytest.mark.parametrize("bad", [None, *VERIFY.SUCCESSORS.values(), VERIFY.A_INTERIM])
def test_parent_chain(monkeypatch, bad):
    parents = {VERIFY.SUCCESSORS["A"]: VERIFY.A_INTERIM,
               VERIFY.A_INTERIM: VERIFY.SUCCESSOR_BASE,
               VERIFY.SUCCESSORS["B"]: VERIFY.SUCCESSOR_BASE}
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
