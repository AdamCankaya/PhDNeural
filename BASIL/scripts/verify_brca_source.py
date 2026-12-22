"""Private A1 source binding 1.0.0. Never load this as a dataset or a research permit."""
import json

from audit_brca_preview import audit, snapshot_dir
from data.adapters.brca.provenance import POLICY, policy_check
from data.adapters.brca.snapshot import encode


def verify_audit_parent(snapshot, candidate):
    """Compare a proposed complete private source lineage with a fresh offline replay.

    Accept no credentials or approval arguments. Success returns None and only verifies
    the audit parent. Consumer-derived measurements need separate validation by B.
    """
    policy_check()
    if not isinstance(candidate, dict) or encode(candidate.get("authorization")) != encode(
            POLICY["authorization"]):
        raise ValueError("Missing or unverified audit scope")
    root = snapshot_dir(snapshot)
    path = root / "audit.json"
    if path.resolve() != path:
        raise ValueError("Linked audit evidence")
    raw = path.read_bytes()
    report = json.loads(raw)
    if encode(report) != raw or encode(candidate) != encode(report["evidence"]["lineage"]):
        raise ValueError("Source parent does not match the private audit")
    audit(root, "replay")
    if path.resolve() != path or path.read_bytes() != raw:
        raise ValueError("Source evidence changed during replay")
