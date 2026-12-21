"""P0 entry point. Synthetic smoke is input-free. Research preflight never opens data."""
from __future__ import annotations

import json
import os
from pathlib import Path
import sys

# Only this module and its small set of reviewed dependencies enter the smoke image.
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE if (HERE / "src").is_dir() else HERE.parent))

from src.integrity.demo import smoke_report
from src.integrity.gate import audit_research
from src.integrity.storage import synthetic_workspace


def main(argv: list[str]) -> int:
    if argv == ["research"] or argv == ["publish"]:
        print(json.dumps(audit_research(), sort_keys=True))
        return 2
    if argv != ["synthetic"]:
        print("P0: expected synthetic, research or publish without additional inputs", file=sys.stderr)
        return 64
    try:
        if any(key.startswith(("BASIL_", "TCGA_", "BRCA_", "ADNI_", "GEO_", "SKIP_"))
               for key in os.environ):
            raise PermissionError
        workspace = synthetic_workspace()
        report = smoke_report()
        target = workspace.artifact("manifests", "smoke.json", create=True)
        for category in ("tmp", "cache", "logs"):
            workspace.artifact(category, "reserved", create=True)
        with target.open("x", encoding="utf-8") as stream:
            json.dump(report, stream, sort_keys=True, allow_nan=False)
    except (OSError, ValueError):
        print("P0: synthetic runtime or storage refused", file=sys.stderr)
        return 2
    # No rows, predictions, metrics or locations in container logs.
    print(json.dumps({key: report[key] for key in
                      ("schema", "run_purpose", "is_synthetic", "warning", "scientific_evidence")},
                     sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
