import sys
import tempfile
import unittest
from pathlib import Path
from pathlib import PurePosixPath
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.integrity import storage


def mount(path="/basil/synthetic", kind="tmpfs"):
    return f"31 20 0:28 / {path} rw,nosuid - {kind} synthetic rw"


class StorageTests(unittest.TestCase):
    def test_mount_must_be_exact_tmpfs_and_have_no_children(self):
        root = PurePosixPath("/basil/synthetic")
        storage._check_mount(mount(), root)
        cases = (
            mount(path="/other"),
            mount() + "\n" + mount("/research"),
            mount(kind="bind"),
            mount() + "\n" + mount("/dev/records"),
            mount() + "\n" + mount("/basil/synthetic/cache"),
            "malformed",
        )
        for value in cases:
            with self.subTest(value=value), self.assertRaises(PermissionError):
                storage._check_mount(value, root)

    def test_effective_uid_and_gid(self):
        storage._check_identity(10001, 10001)
        for uid, gid in ((0, 10001), (10001, 0), (10002, 10001), (10001, 10002)):
            with self.subTest(uid=uid, gid=gid), self.assertRaises(PermissionError):
                storage._check_identity(uid, gid)

    def test_artifact_rejects_traversal_and_category(self):
        workspace = object.__new__(storage.SyntheticWorkspace)
        object.__setattr__(workspace, "root", storage.SYNTHETIC_ROOT)
        with patch.object(storage, "_check_root"), patch.object(storage, "_identity", return_value=(10001, 10001)), patch.object(storage, "_mountinfo", return_value=mount()):
            for category, parts in (("cache", ("..", "outside")), ("research", ("record",))):
                with self.subTest(category=category), self.assertRaises((ValueError, PermissionError)):
                    workspace.artifact(category, *parts)

    def test_direct_construction_checks_live_boundary(self):
        with patch.object(storage, "_identity", return_value=(10001, 10001)), patch.object(storage, "_mountinfo", return_value=mount()), patch.object(storage, "_check_root", side_effect=PermissionError("mock denied")):
            with self.assertRaises(PermissionError):
                storage.SyntheticWorkspace()

    def test_symlink_and_nonregular_destinations_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            with (patch.object(storage, "_check_root"),
                  patch.object(storage, "_identity", return_value=(10001, 10001)),
                  patch.object(storage, "_mountinfo", return_value=mount())):
                workspace = storage.SyntheticWorkspace(root)
                for kind in storage.ARTIFACTS:
                    self.assertEqual(workspace.artifact(kind, "item", create=True),
                                     root / kind / "item")
                with patch.object(Path, "is_symlink", return_value=True), self.assertRaises(PermissionError):
                    workspace.artifact("cache", "item")
                (root / "cache" / "folder").mkdir()
                with self.assertRaises(PermissionError):
                    workspace.artifact("cache", "folder")
                source = root / "cache" / "item"
                source.write_bytes(b"fabricated")
                (root / "cache" / "alias").hardlink_to(source)
                with self.assertRaises(PermissionError):
                    workspace.artifact("cache", "alias")
