"""Independent A1 acceptance probe. Fabricated bytes only, never a live source."""

import json
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tests"))
from test_p0_a1_replay import assay, fabricated, snapshot  # noqa: E402


def no_download(*_):
    raise RuntimeError("unexpected attempt to fetch a replacement")


def rejected(root, row, offline):
    try:
        assay.acquire(root, row, offline=offline, get=no_download)
    except ValueError:
        return True
    return False


def main():
    failures = 0
    for offline in (True, False):
        for origin in (None, "synthetic", "", "unverified"):
            with TemporaryDirectory() as name:
                root = Path(name)
                _, row, raw = fabricated(5)
                original = assay.acquire(root, row, get=lambda *_: raw)
                replay = assay.acquire(root, row, offline=offline, get=no_download)
                if replay != original or replay.get("origin") != "GDC":
                    raise ValueError("positive control did not reproduce a valid receipt")
                path = next(root.rglob("*.receipt"))
                changed = json.loads(path.read_bytes())
                if origin is None:
                    del changed["origin"]
                else:
                    changed["origin"] = origin
                tampered = snapshot.encode(changed)
                path.write_bytes(tampered)
                if not rejected(root, row, offline) or path.read_bytes() != tampered:
                    failures += 1
    if failures:
        raise SystemExit(f"A1 blocked: {failures}/8 altered receipt origins were accepted or rewritten")
    print("PASS A1 receipt origin, eight offline and restart refusals")


if __name__ == "__main__":
    main()
