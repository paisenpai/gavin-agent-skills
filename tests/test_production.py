import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from production import ROOT, manifest, verify_files
from release import write_archive


class Production(unittest.TestCase):
    def test_release_uses_exact_committed_bytes(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "test.zip"
            write_archive(path, "HEAD")
            verify_files(path)
            first = path.read_bytes()
            write_archive(path, "HEAD")
            self.assertEqual(path.read_bytes(), first)

    def test_archive_rejects_removed_extra_and_modified_files(self):
        paths = manifest()
        with tempfile.TemporaryDirectory() as folder:
            archive = Path(folder) / "test.zip"
            for change in ("extra", "missing", "modified"):
                with self.subTest(change=change), zipfile.ZipFile(archive, "w") as build:
                    for name in paths:
                        if name == "LICENSE" and change == "missing":
                            continue
                        data = (ROOT / name).read_bytes()
                        if name == "LICENSE" and change == "modified":
                            data += b"changed"
                        build.writestr("test/" + name, data)
                    if change == "extra":
                        build.writestr("test/AGENTS.md", b"development only")
                with self.assertRaises(ValueError):
                    verify_files(archive)
