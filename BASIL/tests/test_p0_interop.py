"""Independent negative cases for shared gate and mandatory test collection."""
import copy
import sys
import tempfile
from pathlib import Path
import unittest
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))
from src.integrity.gate import audit_research, require_publication, require_research
from src.integrity.demo import smoke_report
from verify_candidate import GOVERNANCE, check_results, ownership_base
from verification import required_suite


class IntegrityChecks(unittest.TestCase):
    def test_only_inherited_reviewed_governance_is_a_shared_baseline(self):
        from unittest.mock import patch
        base = "1" * 40
        for ancestor, expected in ((base, base), ("2" * 40, base), (GOVERNANCE, GOVERNANCE)):
            with self.subTest(ancestor=ancestor), patch("verify_candidate.git") as git:
                git.side_effect = [base.encode(), base.encode(), ancestor.encode()]
                self.assertEqual(ownership_base(base, "tip"), expected)
                git.assert_called_with("merge-base", GOVERNANCE, "tip")
        for answers in ([b"unrelated"], [base.encode(), b"unrelated"]):
            with self.subTest(answers=answers), patch("verify_candidate.git", side_effect=answers):
                with self.assertRaisesRegex(ValueError, "base"):
                    ownership_base(base, "tip")


    def test_mandatory_suite_refuses_omissions_and_expected_failures(self):
        from unittest.mock import patch
        for skipped, xfail, deselected, expected in (
            (False, False, [], 0), (False, None, [], 0), (True, None, [], 1),
            (False, "pending", [], 1), (False, "", [], 1), (False, None, ["test"], 1),
        ):
            with self.subTest(skipped=skipped, xfail=xfail, deselected=deselected):
                with patch.object(required_suite, "omissions", []):
                    session = SimpleNamespace(exitstatus=0)
                    required_suite.pytest_deselected(deselected)
                    required_suite.pytest_runtest_logreport(SimpleNamespace(skipped=skipped, wasxfail=xfail))
                    required_suite.pytest_sessionfinish(session, 0)
                    self.assertEqual(session.exitstatus, expected)

    def test_missing_or_skipped_replay_is_a_failure(self):
        with tempfile.TemporaryDirectory() as temp:
            document = Path(temp) / "suite.xml"
            required = {
                "test_brca_model_integration": "test_synthetic_replay",
                "test_p0_r12_chronology": "test_r12_complete_upstream_binding",
            }
            modules = set(required)
            for target in modules:
                for tag in ("<skipped/>", "<error/>", "<failure/>", ""):
                    with self.subTest(target=target, tag=tag):
                        cases = "".join(
                            f'<testcase classname="{module}.C" name="{name}">'
                            f'{tag if module == target else ""}</testcase>'
                            for module, name in required.items()
                        )
                        document.write_text(f"<testsuite>{cases}</testsuite>")
                        if tag:
                            with self.assertRaises(ValueError):
                                check_results(document, modules)
                            continue
                        check_results(document, modules)
                        with self.assertRaises(ValueError):
                            check_results(document, modules | {"test_missing"})
                        # Keep both modules present but misattribute a required case.
                        altered = cases.replace(f'{target}.C', 'other.C')
                        document.write_text(
                            f'<testsuite>{altered}<testcase classname="{target}.C" '
                            'name="unrelated"/></testsuite>'
                        )
                        with self.assertRaises(ValueError):
                            check_results(document, modules)

    def test_falsified_report_must_not_release(self):
        original = smoke_report()
        for stage in ("preprocessing", "checkpoint", "prediction", "metric", "cache", "export"):
            report = copy.deepcopy(original)
            report.update(is_synthetic=False, data_origin="real_patient", run_purpose="research",
                          warning="", artifact=stage, scientific_evidence=True,
                          sha256="0" * 64, synthetic_record_count=0, research_eligible=True)
            with self.subTest(stage=stage):
                with self.assertRaises(PermissionError):
                    require_publication(report)
                with self.assertRaises(PermissionError):
                    require_research(report)
                self.assertFalse(audit_research(report)["authorized"])
