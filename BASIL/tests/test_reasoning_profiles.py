from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path

SCRIPT = (
    Path(__file__).resolve().parents[1] / "scripts" / "validate_reasoning_profiles.py"
)
SPEC = importlib.util.spec_from_file_location("validate_reasoning_profiles", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)


class ProfileValidationTests(unittest.TestCase):
    def test_repository_templates_are_valid_and_inactive(self) -> None:
        self.assertEqual(MODULE.validate(), [])

    def test_missing_template_fails_closed(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            errors = MODULE.validate(Path(directory))
        self.assertEqual(len(errors), 5)
        self.assertTrue(all("cannot read valid TOML" in error for error in errors))

    def test_rejects_unsupported_effort(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for source in MODULE.PROFILE_DIR.glob("*.toml"):
                (root / source.name).write_text(
                    source.read_text(encoding="utf-8"), encoding="utf-8"
                )
            path = root / "routine_worker.toml"
            path.write_text(
                path.read_text(encoding="utf-8").replace('"medium"', '"ultra"'),
                encoding="utf-8",
            )
            errors = MODULE.validate(root)
        self.assertTrue(
            any("unsupported reasoning effort 'ultra'" in e for e in errors)
        )

    def test_rejects_reviewer_write_capability(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for source in MODULE.PROFILE_DIR.glob("*.toml"):
                (root / source.name).write_text(
                    source.read_text(encoding="utf-8"), encoding="utf-8"
                )
            path = root / "scientific_reviewer.toml"
            path.write_text(
                path.read_text(encoding="utf-8").replace("Do not write", "May write"),
                encoding="utf-8",
            )
            errors = MODULE.validate(root)
        self.assertTrue(
            any(
                "developer_instructions must include 'Do not write'" in e
                for e in errors
            )
        )

    def test_rejects_sandbox_override_and_unknown_field(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for source in MODULE.PROFILE_DIR.glob("*.toml"):
                content = source.read_text(encoding="utf-8")
                if source.stem == "routine_worker":
                    content += '\nsandbox_mode = "read-only"\n'
                (root / source.name).write_text(content, encoding="utf-8")
            errors = MODULE.validate(root)
        self.assertTrue(any("unsupported fields: sandbox_mode" in e for e in errors))

    def test_bad_utf8_and_wrong_field_types_fail_without_exception(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for source in MODULE.PROFILE_DIR.glob("*.toml"):
                (root / source.name).write_bytes(source.read_bytes())
            (root / "routine_worker.toml").write_bytes(b"\\xff")
            errors = MODULE.validate(root)
        self.assertTrue(
            any("routine_worker.toml: cannot read valid TOML" in e for e in errors)
        )

    def test_rejects_unexpected_profile(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for source in MODULE.PROFILE_DIR.glob("*.toml"):
                (root / source.name).write_text(
                    source.read_text(encoding="utf-8"), encoding="utf-8"
                )
            (root / "extra.toml").write_text("name='extra'", encoding="utf-8")
            errors = MODULE.validate(root)
        self.assertTrue(any("unexpected profile files: extra" in e for e in errors))

    def test_rejects_activation_by_accidental_template_edit(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for source in MODULE.PROFILE_DIR.glob("*.toml"):
                content = source.read_text(encoding="utf-8")
                if source.stem == "critical_reviewer":
                    content = content.replace(
                        "# INACTIVE TEMPLATE", "# ACTIVE TEMPLATE"
                    )
                (root / source.name).write_text(content, encoding="utf-8")
            errors = MODULE.validate(root)
        self.assertTrue(any("explicitly inactive" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
