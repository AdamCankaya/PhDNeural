"""P0 development-only, process-local storage. No filesystem artifact I/O."""
from __future__ import annotations

import hashlib
import json
import tempfile
from pathlib import Path

from ..adapters.brca.b_provenance import Ephemeral, evidence_for, fingerprint

PRIVATE = Path(__file__).resolve().parents[3] / "data" / "private" / "brca" / "v1"


def digest(value) -> str:
    data = json.dumps(value, sort_keys=True, allow_nan=False, separators=(",", ":"))
    return hashlib.sha256(data.encode()).hexdigest()


class SyntheticArchive(Ephemeral):
    """Hold only authenticated development objects. No load-from-file constructor."""
    def __init__(self):
        self._development = None
        self._fits = {}

    def _bind(self, dev):
        evidence_for(dev)
        if self._development is not None:
            evidence_for(self._development)
            if fingerprint(self._development) != fingerprint(dev):
                raise ValueError("conflicting reservation")
        self._development = dev

    def _state(self, fitted, *, save):
        evidence_for(fitted)
        dev = self._development
        if dev is None or evidence_for(dev) != fitted.development_lineage:
            raise ValueError("cache has no matching development parent")
        content = fingerprint(fitted)
        prior = self._fits.get(fitted.fold_id)
        if prior != content and (not save or prior is not None):
            raise ValueError("missing or conflicting fitted state")
        if save:
            self._fits[fitted.fold_id] = content


def require_memory(store):
    if type(store) is not SyntheticArchive:
        raise ValueError("filesystem storage disabled")
    return store


def check_c_sandbox(directory):
    """C 1.0 passes an empty TemporaryDirectory. Never open an artifact there."""
    if type(directory) is not type(Path()) or not directory.is_absolute():
        raise ValueError("temporary synthetic context required")
    root = Path(tempfile.gettempdir())
    if (directory.parent != root or not directory.name.startswith("tmp")
            or directory.resolve() != directory or not directory.is_dir()
            or directory.is_relative_to(PRIVATE) or PRIVATE.is_relative_to(directory)
            or any(p.is_symlink() or getattr(p, "is_junction", lambda: False)()
                   for p in (directory, *directory.parents))):
        raise ValueError("invalid synthetic sandbox")


# Legacy paths can never authorize either origin.
def location(*args, **kwargs):
    raise ValueError("filesystem storage disabled")


publish = verify = location
