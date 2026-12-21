"""Synthetic A2 to B3 to C3 check for the integrated tree."""

import json
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.evaluation.brca import BinaryPolicy, evaluate
from src.evaluation.brca_oof import Design, run_oof
from src.models.brca_baselines import Fold


def replay(endpoint_dir: Path) -> None:
    """Use only the explicitly synthetic A2 projection. No cohort or research fallback."""
    from src.data.adapters.brca.provisional import synthetic_projection
    from src.data.adapters.brca.research_loader import Cohort, Flow, Observation
    from src.data.preprocessing.brca import Options, fit
    from src.data.splitting.brca import SplitPolicy, reserve_once

    spec = json.loads((endpoint_dir / "endpoint.schema.json").read_text(encoding="utf8"))
    example = json.loads((endpoint_dir / "synthetic.json").read_text(encoding="utf8"))
    policy = BinaryPolicy.from_endpoint(spec)
    schema, examples = synthetic_projection(spec, example)
    # Repeat the two toy vectors under distinct artificial keys to exercise folds.
    rows = tuple(
        Observation(f"fake-case-{i}", f"fake-person-{i}", f"fake-specimen-{i}",
                    f"fake-aliquot-{i}", *examples[i % 2][1:])
        for i in range(20)
    )
    cohort = Cohort(schema, rows, Flow(20, 20, 20, {}, {}, {}))
    split = SplitPolicy("synthetic-split-v1", 42, 4, 0.2, True, 1, 2, 1, 4)
    with TemporaryDirectory() as tmp:
        dev = reserve_once(cohort, split, Path(tmp))
        folds = []
        roster = []
        for i in range(split.folds):
            train, valid = dev.partition(i)
            roster.append(tuple((r.case_id, r.label) for r in valid))
            fitted = fit(dev, i, Options(standardize=True),
                         train_participant_ids=tuple(r.case_id for r in train))
            folds.append(Fold(**fitted.payload(dev).as_kwargs()))
        axes = tuple(tuple(gene for gene, _ in schema.columns) for _ in folds)
        design = Design(tuple(roster), axes, schema.class_labels, (13, 29), split.seed,
                        schema.endpoint_version, split.split_version, schema.snapshot_id,
                        "synthetic-integration", True)
        report = evaluate(run_oof(design, tuple(folds)), policy)
        assert len(report["by_seed"]) == 2
        assert all(s["pooled"]["n"] == len(dev.rows) for s in report["by_seed"])
        assert report == evaluate(run_oof(design, tuple(folds)), policy)


class IntegrationTests(unittest.TestCase):
    @unittest.skipUnless(
        (ROOT / "experiments/brca/endpoint.schema.json").is_file()
        and (ROOT / "src/data/preprocessing/brca.py").is_file(),
        "requires A2 and B3 in the same checkout",
    )
    def test_synthetic_replay(self):
        replay(ROOT / "experiments/brca")
