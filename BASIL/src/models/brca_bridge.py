"""Explicit A and B synthetic bridge. No filesystem or research entry point."""

from __future__ import annotations

from dataclasses import asdict, replace

from src.models.brca_baselines import Fold, validate_fold
from src.models.brca_provenance import (
    A_COMPANION, WARNING, _issue, digest, parents, shared_digest, verify_endpoint,
)

# Known answers from A 496d0977 and B cb33b9a. Only the synthetic replay in
# test_brca_model_integration is supported. No caller-supplied trust anchor.
FIXTURE_PARENT = "c0745dbce7310463c9c8b8601cedc1760325ff0b27d4b3c83885e680f10cf61b"
DEVELOPMENT_RECEIPT = "03964c1526abf7e26a6390b2ad133c865832b8b1ec6ca505b029246f1f1f1ff6"


def verify_source(spec, companion, example, parent):
    """Validate the entire declaration and A's measurement and label bindings."""
    from src.data.adapters.brca.endpoint import validate_contract
    from src.data.adapters.brca.fixture_parent import verify_fixture_parent

    if shared_digest(companion) != A_COMPANION:
        raise ValueError("unverified source policy")
    validate_contract(spec)
    verify_endpoint(spec, companion["endpoint_sha256"])
    verified = verify_fixture_parent(example, companion["fixture_policy"], parent)
    if shared_digest(verified) != FIXTURE_PARENT or verified["warning"] != WARNING:
        raise ValueError("unverified fixture parent")
    return verified


def verified_fold(*, spec, companion, example, parent, development, receipt,
                  fitted, payload) -> Fold:
    """Authenticate B's exact development projection, refit and compare every input.

    The caller supplies neither a trust root nor an authorization. The reviewed
    synthetic receipt covers the complete restricted development rows, features,
    versioned schema, split policy, membership and validation assignments.
    """
    from src.data.preprocessing.brca import DevelopmentFold, Fitted, Options, fit, verify_payload
    from src.data.splitting.brca import Development

    verified = verify_source(spec, companion, example, parent)
    if (type(development) is not Development or type(fitted) is not Fitted
            or type(payload) is not DevelopmentFold or type(receipt) is not str
            or receipt != DEVELOPMENT_RECEIPT or development.receipt != receipt):
        raise ValueError("unverified development or partition receipt")
    if (development.schema.is_synthetic is not True
            or development.schema.snapshot_id != verified["snapshot_id"]
            or development.schema.endpoint_version != verified["endpoint_version"]):
        raise ValueError("incompatible snapshot or endpoint")
    # B checks live issuance, including each array. C still replays its pinned policy below.
    verify_payload(development, receipt, fitted, payload)
    train, valid = development.partition(payload.fold_id)
    mapping = tuple((r.case_id, r.participant_id) for r in (*train, *valid))
    if len(set(v for _, v in mapping)) != len(mapping):
        raise ValueError("ambiguous participant mapping")
    fresh = fit(development, payload.fold_id, Options(standardize=True),
                train_participant_ids=tuple(r.case_id for r in train))
    if digest(fitted) != digest(fresh):
        raise ValueError("unverified preprocessing state")
    expected = fresh.payload(development)
    if digest(payload) != digest(expected):
        raise ValueError("development fold does not match replay")
    # Use only independently rebuilt arrays. No references to mutable caller arrays.
    fold = Fold(**expected.as_kwargs())
    evidence = parents(
        fold, source=verified["source"], label_origin=verified["label_origin"],
        checksums=(*verified["parent_artifact_ids"], FIXTURE_PARENT), receipt=receipt,
        transform=digest(asdict(fresh)), mapping=mapping,
    )
    result = _issue(replace(fold, evidence=evidence))
    validate_fold(result)
    return result
