"""Fail-closed synthetic storage capability for an isolated Linux container."""
from __future__ import annotations

import os
import stat
from dataclasses import dataclass
from pathlib import Path

SYNTHETIC_ROOT = Path("/basil/synthetic")
ARTIFACTS = (
    "raw", "processed", "fixtures", "intermediate", "preprocessing",
    "partitions", "cache", "checkpoints", "predictions", "metrics",
    "manifests", "reports", "exports", "tmp", "logs",
)


def _unescape_mount(value: str) -> str:
    for encoded, decoded in ((r"\040", " "), (r"\011", "\t"),
                             (r"\012", "\n"), (r"\134", "\\")):
        value = value.replace(encoded, decoded)
    return value


def _mount_points(text: str) -> list[tuple[str, str]]:
    points = []
    for line in text.splitlines():
        before, separator, after = line.partition(" - ")
        if not separator:
            raise PermissionError("malformed mount table")
        left, right = before.split(), after.split()
        if len(left) < 5 or len(right) < 2:
            raise PermissionError("malformed mount entry")
        points.append((_unescape_mount(left[4]), right[0]))
    return points


def _check_mount(text: str, root: Path) -> None:
    points = _mount_points(text)
    exact = [(path, kind) for path, kind in points if path == str(root)]
    if len(exact) != 1 or exact[0][1] != "tmpfs":
        raise PermissionError("synthetic root must be a dedicated tmpfs mount")
    # A deployment override must not add other data mounts outside the tmpfs.
    for path, kind in points:
        if path in ("/", str(root), "/etc/hosts", "/etc/hostname", "/etc/resolv.conf"):
            continue
        if path in {"/dev", "/dev/pts", "/dev/mqueue", "/dev/shm", "/dev/console"}:
            continue
        if path.split("/")[1:2] in (["proc"], ["sys"]) and kind in {
                "proc", "sysfs", "tmpfs", "cgroup", "cgroup2", "devtmpfs"}:
            continue
        raise PermissionError("unapproved data mount")
    prefix = str(root).rstrip("/") + "/"
    if any(path.startswith(prefix) for path, _ in points):
        raise PermissionError("nested mounts are forbidden")


def _check_identity(uid: int, gid: int) -> None:
    if uid != 10001 or gid != 10001:
        raise PermissionError("synthetic runtime requires uid and gid 10001")


def _identity() -> tuple[int, int]:
    if os.name != "posix":
        raise PermissionError("synthetic runtime requires an isolated Linux container")
    return os.geteuid(), os.getegid()


def _mountinfo() -> str:
    return Path("/proc/self/mountinfo").read_text()


def _check_root(root: Path, uid: int, gid: int, mountinfo: str) -> None:
    if os.name != "posix" or root != SYNTHETIC_ROOT:
        raise PermissionError("synthetic capability requires its fixed Linux container root")
    _check_identity(uid, gid)
    _check_mount(mountinfo, root)
    cursor = root
    while cursor != cursor.parent:
        if cursor.is_symlink():
            raise PermissionError("symlinks in the storage root are forbidden")
        cursor = cursor.parent
    if not root.is_dir():
        raise PermissionError("synthetic tmpfs is unavailable")
    info = root.stat()
    if info.st_uid != 10001 or info.st_gid != 10001 or stat.S_IMODE(info.st_mode) != 0o700:
        raise PermissionError("synthetic root must be owned by uid/gid 10001 with mode 0700")


@dataclass(frozen=True)
class SyntheticWorkspace:
    """Validated capability. Construction cannot override identity or storage root."""

    root: Path = SYNTHETIC_ROOT

    def __post_init__(self) -> None:
        uid, gid = _identity()
        _check_root(self.root, uid, gid, _mountinfo())

    def artifact(self, category: str, *parts: str, create: bool = False) -> Path:
        uid, gid = _identity()
        _check_root(self.root, uid, gid, _mountinfo())
        if category not in ARTIFACTS or not parts:
            raise ValueError("unknown artifact category or empty path")
        if any(not isinstance(p, str) or p in ("", ".", "..") or "/" in p or "\\" in p
               or ":" in p for p in parts):
            raise ValueError("unsafe artifact component")
        relative = Path(category, *parts)
        if relative.is_absolute() or any(p in ("", ".", "..") for p in relative.parts):
            raise ValueError("unsafe relative artifact path")
        target = self.root / relative
        cursor = self.root
        for component in relative.parts:
            cursor = cursor / component
            if cursor.is_symlink():
                raise PermissionError("symbolic links are forbidden")
        if create:
            target.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        for candidate in (target, *target.parents):
            if candidate == self.root.parent:
                break
            if candidate.is_symlink():
                raise PermissionError("symbolic links are forbidden")
            if candidate.exists():
                info = candidate.stat()
                if candidate == target and not stat.S_ISREG(info.st_mode):
                    raise PermissionError("artifact must be a regular file")
                if stat.S_ISREG(info.st_mode) and info.st_nlink != 1:
                    raise PermissionError("hard-linked artifacts are forbidden")
        if not target.resolve(strict=False).is_relative_to(self.root):
            raise PermissionError("artifact escapes synthetic root")
        return target


def synthetic_workspace() -> SyntheticWorkspace:
    """Return the fixed synthetic capability after live identity and mount checks."""
    return SyntheticWorkspace()
