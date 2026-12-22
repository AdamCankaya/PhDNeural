"""Validate inactive BASIL reasoning-profile templates without runtime claims."""

from __future__ import annotations

import argparse
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROFILE_DIR = ROOT / "docs" / "agents" / "reasoning" / "templates"
EXPECTED = {
    "routine_worker": "medium",
    "engineering_worker": "high",
    "critical_reviewer": "xhigh",
    "scientific_reviewer": "xhigh",
    "integrity_auditor": "xhigh",
}
EFFORTS = {"medium", "high", "xhigh"}
FIELDS = {
    "name",
    "description",
    "developer_instructions",
    "model",
    "model_reasoning_effort",
}


def validate(directory: Path = PROFILE_DIR) -> list[str]:
    """Return all profile errors. The templates are not activated by this check."""
    errors: list[str] = []
    for name, effort in EXPECTED.items():
        path = directory / f"{name}.toml"
        try:
            source = path.read_text(encoding="utf-8")
            profile = tomllib.loads(source)
        except (OSError, UnicodeError, tomllib.TOMLDecodeError) as exc:
            errors.append(f"{path.name}: cannot read valid TOML ({exc})")
            continue
        if profile.get("name") != name:
            errors.append(f"{path.name}: name must be {name!r}")
        unknown = set(profile) - FIELDS
        if unknown:
            errors.append(
                f"{path.name}: unsupported fields: {', '.join(sorted(unknown))}"
            )
        if profile.get("model") != "gpt-6.3-astra":
            errors.append(f"{path.name}: model must be gpt-6.3-astra")
        actual_effort = profile.get("model_reasoning_effort")
        if not isinstance(actual_effort, str):
            errors.append(f"{path.name}: model_reasoning_effort must be a string")
        elif actual_effort not in EFFORTS:
            errors.append(
                f"{path.name}: unsupported reasoning effort {actual_effort!r}"
            )
        elif actual_effort != effort:
            errors.append(f"{path.name}: expected {effort}, got {actual_effort}")
        description = profile.get("description", "")
        if not isinstance(description, str) or len(description.strip()) < 35:
            errors.append(
                f"{path.name}: description must state bounded responsibilities"
            )
        instructions = profile.get("developer_instructions")
        if not isinstance(instructions, str) or len(instructions.strip()) < 80:
            errors.append(
                f"{path.name}: developer_instructions must be a nonempty bounded policy"
            )
        for token, field in (
            (profile.get("name"), "name"),
            (profile.get("model"), "model"),
            (actual_effort, "model_reasoning_effort"),
        ):
            if not isinstance(token, str):
                errors.append(f"{path.name}: {field} must be a string")
        if isinstance(instructions, str):
            requirements = [
                "Do not spawn",
                "Stop and report",
                "no permanent identity",
                "confidential",
                "delegated paths",
                "audit_worker",
            ]
            if effort == "xhigh":
                requirements.extend(
                    ["Do not write", "read-only tool and permission restrictions"]
                )
            else:
                requirements.append("track_worker")
            for requirement in requirements:
                if requirement.casefold() not in instructions.casefold():
                    errors.append(
                        f"{path.name}: developer_instructions must include {requirement!r}"
                    )
        if not source.lstrip().startswith("# INACTIVE TEMPLATE"):
            errors.append(f"{path.name}: template must be explicitly inactive")
    unexpected = {p.stem for p in directory.glob("*.toml")} - set(EXPECTED)
    if unexpected:
        errors.append(f"unexpected profile files: {', '.join(sorted(unexpected))}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--directory", type=Path, default=PROFILE_DIR)
    args = parser.parse_args()
    errors = validate(args.directory)
    if errors:
        print("Profile template validation failed")
        print("\n".join(f"- {error}" for error in errors))
        return 1
    print(
        f"Validated {len(EXPECTED)} inactive profile templates. No runtime activation was tested."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
