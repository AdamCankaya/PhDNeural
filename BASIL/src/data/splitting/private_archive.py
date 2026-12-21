"""Create-once JSON artifacts. No object deserialization or replacement of existing files."""
from __future__ import annotations

import hashlib
import json
import os
import tempfile
from pathlib import Path

PRIVATE = Path(__file__).resolve().parents[3] / "data" / "private" / "brca" / "v1"


def encode(value) -> bytes:
    return json.dumps(value, sort_keys=True, allow_nan=False, separators=(",", ":")).encode()


def digest(value) -> str:
    return hashlib.sha256(encode(value)).hexdigest()


def location(directory: Path, synthetic: bool, name: str) -> Path:
    root = Path(directory).resolve()
    if synthetic is not True and not root.is_relative_to(PRIVATE):
        raise ValueError("research artifacts require the private archive")
    target = root / name
    if target.is_symlink():
        raise ValueError("artifact cannot be a symbolic link")
    return target


def publish(path: Path, payload: dict) -> None:
    """Publish a complete file atomically, or check exact equality on retry."""
    content = encode(payload) + b"\n"
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        temporary = Path(stream.name)
        try:
            stream.write(content)
            stream.flush()
            os.fsync(stream.fileno())
        except BaseException:
            stream.close()
            temporary.unlink(missing_ok=True)
            raise
    try:
        try:
            os.link(temporary, path)
        except FileExistsError:
            verify(path, payload)
    finally:
        temporary.unlink(missing_ok=True)


def verify(path: Path, payload: dict) -> None:
    if path.is_symlink() or path.read_bytes() != encode(payload) + b"\n":
        raise ValueError("incompatible or damaged private artifact")
