"""BASIL-ARP-001 recommendation aid. It cannot select or observe runtime effort."""

from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass
from pathlib import Path

LEVEL = {"medium": 1, "high": 2, "extra high": 3}
RUNTIME_EFFORTS = ("medium", "high", "xhigh")
EFFORT_INPUTS = (*LEVEL, "xhigh")
FIXED_WORKERS = ("track_worker", "audit_worker")
TAG_LEVEL = {
    "pr-status": "medium",
    "formatting": "medium",
    "handoff": "medium",
    "inventory": "medium",
    "diagnostics": "medium",
    "implementation": "high",
    "debugging": "high",
    "synthesis": "high",
    "tests": "high",
    "preprocessing": "high",
    "endpoint": "extra high",
    "power": "extra high",
    "contamination": "extra high",
    "complex-integration": "extra high",
    "authorization": "extra high",
    "leakage": "extra high",
    "statistical-method": "extra high",
    "p0": "extra high",
    "novelty": "extra high",
    "technical-judgment": "high",
    "security": "extra high",
    "integrity": "extra high",
    "conflicting-evidence": "extra high",
    "scientific-acceptance": "extra high",
}
ROLES = {"01", "02", "03", "04", "05", "06", "07", "temporary"}


@dataclass(frozen=True)
class Decision:
    recommended_effort: str
    requested_effort: str | None
    effective_effort: None
    configured_worker_effort: str | None
    verification_status: str
    fallback_behavior: str
    rationale: str


def classify(
    tags: tuple[str, ...],
    *,
    parent_effort: str | None = None,
    role: str | None = None,
    boundary_change: bool = False,
    repeated_failure: bool = False,
    prior_effort: str | None = None,
    complexity_resolved: bool = False,
    independent_remaining: bool = False,
    requested_effort: str | None = None,
    worker: str | None = None,
    mandatory_audit: bool = False,
    skip_review: bool = False,
    claim_permanent_authority: bool = False,
) -> Decision:
    """Apply policy to supplied tags. No runtime calls or authorization decisions."""
    if parent_effort == "xhigh":
        parent_effort = "extra high"
    if prior_effort == "xhigh":
        prior_effort = "extra high"
    normalized = tuple(t.strip().lower() for t in tags)
    invalid = sorted(set(normalized) - TAG_LEVEL.keys())
    if not normalized or invalid:
        raise ValueError(f"provide recognized tags; unsupported tags: {invalid}")
    if role is not None and role not in ROLES:
        raise ValueError("unsupported role: use 01-07 or temporary")
    if claim_permanent_authority:
        raise ValueError("policy grants no permanent authority")
    if skip_review:
        raise ValueError("this advisory tool cannot waive review or decide exemptions")
    if prior_effort is not None and prior_effort not in LEVEL:
        raise ValueError("unsupported prior effort")
    target = max((TAG_LEVEL[t] for t in normalized), key=LEVEL.get)
    if boundary_change or repeated_failure:
        target = "extra high"
    if prior_effort in LEVEL and not (complexity_resolved and independent_remaining):
        target = max((target, prior_effort), key=LEVEL.get)
    if mandatory_audit:
        target = max((target, "high"), key=LEVEL.get)
    if parent_effort is not None and parent_effort not in LEVEL:
        raise ValueError("unsupported parent effort")
    fallback = "Advisory only. The parent must verify all required reviews and tests independently of this recommendation."
    if role == "temporary":
        fallback += (
            " Delegated scope only. No permanent authority or additional access."
        )
    if parent_effort is None:
        fallback += (
            " Parent effort unknown. Verify any capability essential for acceptance."
        )
    elif LEVEL[parent_effort] < LEVEL[target]:
        fallback += f" Parent is {parent_effort} and target is {target}. Request authorized higher-effort review or disclose this limitation."
    configured = "medium" if worker in FIXED_WORKERS else None
    if configured:
        fallback += " Fixed gpt-6-luna worker configured at medium in the documented host. Preserve mandatory roles."
        if target != "medium":
            fallback += " Parent must reconcile the effort gap and obtain any required independent review."
    elif worker is not None:
        fallback += " Unverified or unsupported profile. Keep the parent workflow and required workers."
    if requested_effort is not None and requested_effort not in RUNTIME_EFFORTS:
        fallback += " Unsupported BASIL effort request. Do not assume a switch."
    if mandatory_audit:
        fallback += " Mandatory independent audit remains required."
    return Decision(
        target,
        requested_effort,
        None,
        configured,
        "unverified (runtime selection unavailable to this tool)",
        fallback,
        "Highest applicable tag, boundary, failure, and unresolved prior-risk classification.",
    )


def find_policy(start: Path) -> Path:
    for directory in (start.resolve(), *start.resolve().parents):
        candidate = directory / "BASIL/docs/agents/ADAPTIVE_REASONING_POLICY.md"
        if candidate.is_file():
            return candidate
    raise FileNotFoundError(
        "canonical BASIL adaptive reasoning policy not found in parent directories"
    )


def validate_policy(start: Path) -> bool:
    text = find_policy(start).read_text(encoding="utf-8")
    return any(
        line.startswith("**BASIL-ARP-001 · Version 1.0.0**")
        for line in text.splitlines()[:5]
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tags", nargs="+", choices=sorted(TAG_LEVEL))
    parser.add_argument("--parent-effort", choices=EFFORT_INPUTS)
    parser.add_argument(
        "--worker", help="Worker name to check against the documented host baseline"
    )
    parser.add_argument(
        "--requested-effort",
        help="Previously submitted effort, if any. No request will be made.",
    )
    parser.add_argument("--role", choices=sorted(ROLES))
    parser.add_argument("--boundary-change", action="store_true")
    parser.add_argument("--repeated-failure", action="store_true")
    parser.add_argument("--prior-effort", choices=EFFORT_INPUTS)
    parser.add_argument("--complexity-resolved", action="store_true")
    parser.add_argument("--independent-remaining", action="store_true")
    parser.add_argument("--mandatory-audit", action="store_true")
    args = parser.parse_args()
    try:
        if not validate_policy(Path(__file__).parent):
            parser.error("BASIL-ARP-001 version mismatch")
    except (OSError, UnicodeError) as exc:
        parser.error(f"Cannot recover the policy ({type(exc).__name__})")
    print(
        json.dumps(
            asdict(
                classify(
                    tuple(args.tags),
                    parent_effort=args.parent_effort,
                    role=args.role,
                    worker=args.worker,
                    requested_effort=args.requested_effort,
                    boundary_change=args.boundary_change,
                    repeated_failure=args.repeated_failure,
                    prior_effort=args.prior_effort,
                    complexity_resolved=args.complexity_resolved,
                    independent_remaining=args.independent_remaining,
                    mandatory_audit=args.mandatory_audit,
                )
            ),
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
