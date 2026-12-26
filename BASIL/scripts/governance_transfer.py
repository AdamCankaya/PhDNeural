"""Fail-closed validation for a future governance-owner cutover receipt.

This helper only checks document structure and revision binding. It does not
authenticate GitHub evidence, grant authority, or initiate a transfer.
"""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

if __package__:
    from . import governance_lifecycle
else:
    import governance_lifecycle


# Set only in a separately reviewed validator revision after the transfer
# record is authorized. None intentionally keeps owner 04 in force.
APPROVED_SHA256: str | None = None
TRUSTED_REVIEW_BASE: str | None = None

_EXPECTED_ACTIVITIES = {
    "Permanent governance adoption",
    "Documentation governance",
}
_EVIDENCE_FIELDS = (
    "release",
    "receipt",
    "verification",
    "approval",
    "implementation",
    "inventory",
)
_ROLE_IDS = {"01", "02", "03", "05", "06"}
_CHANGE_ID = re.compile(r"GOV-[0-9]{4}-[0-9]{3}\Z")
_REVISION = re.compile(r"[0-9a-f]{40}\Z")
_UTC_TIMESTAMP = re.compile(
    r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z\Z"
)


def _reject_constant(value: str) -> None:
    raise ValueError(f"non-standard JSON constant {value}")


def _unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key {key!r}")
        result[key] = value
    return result


def _read_candidate(path: Path, errors: list[str]) -> dict[str, Any] | None:
    try:
        if path.is_symlink():
            errors.append("governance transfer receipt cannot be a symlink")
            return None
        raw = path.read_bytes().replace(b"\r\n", b"\n")
    except FileNotFoundError:
        if APPROVED_SHA256 is not None:
            errors.append("pinned governance transfer receipt is missing")
        return None
    except OSError as exc:
        errors.append(f"governance transfer receipt cannot be read: {exc}")
        return None

    if APPROVED_SHA256 is None:
        errors.append(
            "governance transfer receipt is not enabled: the validator has no separately reviewed SHA-256 pin"
        )
        return None
    if (not isinstance(APPROVED_SHA256, str) or not re.fullmatch(r"[0-9a-f]{64}", APPROVED_SHA256)
            or APPROVED_SHA256 == "0" * 64):
        errors.append("governance transfer validator SHA-256 pin is malformed")
        return None
    if hashlib.sha256(raw).hexdigest() != APPROVED_SHA256:
        errors.append("governance transfer receipt does not match the reviewed SHA-256 pin")
        return None

    try:
        document = json.loads(
            raw.decode("utf-8"),
            object_pairs_hook=_unique_object,
            parse_constant=_reject_constant,
        )
    except (ValueError, RecursionError) as exc:
        errors.append(f"governance transfer receipt is invalid JSON: {exc}")
        return None
    if not isinstance(document, dict):
        errors.append("governance transfer receipt must be one JSON object")
        return None
    return document


def _validate_document(document: dict[str, Any], errors: list[str]) -> str | None:
    required = {
        "change_id",
        "revision",
        "previous_owner",
        "owner",
        "effective_utc",
        *_EVIDENCE_FIELDS,
        "verifier",
        "non_producer",
    }
    if set(document) != required:
        errors.append("governance transfer receipt has missing or unexpected fields")
        return None

    if not isinstance(document["change_id"], str) or not _CHANGE_ID.fullmatch(
        document["change_id"]
    ):
        errors.append("governance transfer change_id must match GOV-YYYY-NNN")
    if (
        not isinstance(document["revision"], str)
        or not _REVISION.fullmatch(document["revision"])
        or document["revision"] == "0" * 40
    ):
        errors.append("governance transfer revision must be a lowercase 40-character commit SHA")

    previous_owner = document["previous_owner"]
    owner = document["owner"]
    if not isinstance(previous_owner, str) or not isinstance(owner, str) or (
        previous_owner,
        owner,
    ) not in {("04", "07"), ("07", "04")}:
        errors.append("governance transfer owner must be 04 to 07 or an explicit 07 to 04 rollback")
        owner = None

    effective_utc = document["effective_utc"]
    if not isinstance(effective_utc, str) or not _UTC_TIMESTAMP.fullmatch(effective_utc):
        errors.append("governance transfer effective_utc must be a strict UTC timestamp ending in Z")
    else:
        try:
            effective = datetime.strptime(effective_utc, "%Y-%m-%dT%H:%M:%SZ").replace(
                tzinfo=timezone.utc
            )
            if effective >= datetime.now(timezone.utc):
                errors.append("governance transfer effective_utc must be in the past")
        except ValueError:
            errors.append("governance transfer effective_utc is not a valid calendar timestamp")

    evidence_ids = [document[field] for field in _EVIDENCE_FIELDS]
    if any(type(value) is not int or value <= 0 for value in evidence_ids):
        errors.append("governance transfer evidence fields must be positive integer GitHub comment IDs")
    elif len(set(evidence_ids)) != len(_EVIDENCE_FIELDS):
        errors.append("governance transfer evidence comment IDs must be distinct")

    verifier = document["verifier"]
    if not isinstance(verifier, str) or verifier not in _ROLE_IDS:
        errors.append("governance transfer verifier must be an eligible numeric role ID")
    if document["non_producer"] is not True:
        errors.append("governance transfer verifier must be recorded as a non-producer")

    return owner


def required_reviews(data):
    """Collect exact reviewer identities, revisions, subjects and receipt links."""
    required = []
    for change in data["changes"]:
        review = change.get("authority_review")
        if review:
            required.append((change["id"], "authority", review["reviewer"], change["revision"],
                             change["approval"], review["receipt"]))
        for row in change["agents"]:
            if row["status"] == "VERIFIED":
                required.append((change["id"], row["id"], row["reviewer"], change["revision"],
                                 row["implementation"], row["verification"]))
    return required


def match_reviews(required, records):
    if not isinstance(records, list):
        return ["invalid independent review receipts"]
    errors = []
    for cid, owner, peer, revision, subject, url in required:
        expected = dict(change=cid, owner=owner, reviewer=peer, revision=revision,
                        subject=subject, receipt=url)
        if (not isinstance(url, str) or "#pullrequestreview-" not in url
                or records.count(expected) != 1):
            errors.append(f"{cid} {owner} lacks an independently recorded reviewer receipt")
    return errors


def _trusted_records(root: Path, revision: str) -> list:
    """Require evidence already present on a separately reviewed ancestor."""
    base = TRUSTED_REVIEW_BASE
    if not isinstance(base, str) or not _REVISION.fullmatch(base) or base == "0" * 40:
        raise ValueError("trusted review base must be pinned separately")
    git = ["git", "-C", str(root)]
    for older, newer in ((revision, base), (base, "HEAD")):
        subprocess.run([*git, "merge-base", "--is-ancestor", older, newer],
                       check=True, capture_output=True)
    raw = subprocess.check_output(
        [*git, "show", base + ":BASIL/docs/agents/review_receipts.json"],
        stderr=subprocess.PIPE,
    )
    return json.loads(raw.decode("utf-8"), object_pairs_hook=_unique_object,
                      parse_constant=_reject_constant)


def _check_ledger(path: Path, document: dict[str, Any], errors: list[str]) -> None:
    """Cross-check the transfer with a completed G2, never a proposed notice."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=_unique_object,
                          parse_constant=_reject_constant)
        if governance_lifecycle.validate(data, _ROLE_IDS | {"04", "07"}):
            raise ValueError("invalid adoption ledger")
        change, = (c for c in data["changes"] if c["id"] == document["change_id"])
        if (change["status"] != "COMPLETE" or change["impact"] != "G2"
                or change["revision"] != document["revision"]
                or change["effective"] != document["effective_utc"][:10]
                or change["authority_review"]["reviewer"] != document["verifier"]
                or not change["approval"].endswith(f"#issuecomment-{document['approval']}")):
            raise ValueError("transfer does not match the approved G2 revision")
        agents = {a["id"]: a for a in change["agents"]}
        for key, field in (("previous_owner", "release"), ("owner", "receipt")):
            row = agents[document[key]]
            if (row["status"] != "VERIFIED" or row["reviewer"] in {"04", "07"}
                    or not row["ack"].endswith(f"#issuecomment-{document[field]}")):
                raise ValueError("transfer needs independent release and receiving evidence")
        # Ledger path is BASIL/docs/agents/governance_adoption.json.
        records = _trusted_records(path.parents[3], document["revision"])
        errors.extend(match_reviews(required_reviews({"changes": [change]}), records))
    except (OSError, ValueError, TypeError, KeyError, RecursionError, AttributeError,
            IndexError, subprocess.CalledProcessError):
        errors.append("governance transfer lacks matching complete, independently reviewed G2 evidence")


def validate_transfer(path: Path, rows: list[list[str]], errors: list[str]) -> None:
    """Validate the governance-owner rows against an approved transfer receipt.

    A missing receipt keeps the incumbent owner 04. A present receipt can
    select owner 07 only if this validator revision pins its LF-normalized bytes and
    every structural and cutover field passes validation. Human reviewers
    must separately authenticate each evidence reference.
    """
    if not isinstance(path, Path):
        errors.append("governance transfer path must be a pathlib.Path")
        return
    if not isinstance(rows, list) or any(
        not isinstance(row, list) or len(row) < 3 or not all(isinstance(v, str) for v in row[:3])
        for row in rows
    ):
        errors.append("responsibility rows have an invalid shape for governance transfer validation")
        return

    document = _read_candidate(path, errors)
    expected_owner = "04"
    if document is not None:
        before = len(errors)
        candidate_owner = _validate_document(document, errors)
        if len(errors) == before:
            _check_ledger(path.with_name("governance_adoption.json"), document, errors)
        if candidate_owner is not None and len(errors) == before:
            expected_owner = candidate_owner

    matches = [row for row in rows if row[0] in _EXPECTED_ACTIVITIES]
    names = [row[0] for row in matches]
    for activity in sorted(_EXPECTED_ACTIVITIES):
        if names.count(activity) != 1:
            errors.append(f"responsibility matrix must contain exactly one {activity} row")
    for row in matches:
        if row[1] != expected_owner or row[2] != expected_owner:
            errors.append(
                f"{row[0]} responsible and coordinator must both remain {expected_owner}"
            )
