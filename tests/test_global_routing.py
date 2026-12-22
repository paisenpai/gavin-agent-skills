from fixtures_home import TARGET
import io
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(TARGET / "scripts"))
import global_routing as routing


class GlobalRouting(unittest.TestCase):
    def test_preserves_override_and_repeats(self):
        with TemporaryDirectory() as tmp, redirect_stdout(io.StringIO()):
            home = Path(tmp).resolve()
            override = home / ".codex/AGENTS.override.md"
            override.parent.mkdir()
            original = b"\xef\xbb\xbfPersonal rules\r\n"
            override.write_bytes(original)
            routing.install(home)
            self.assertEqual(override.read_bytes(), original)
            for _ in range(2):
                routing.install(home, True)
            self.assertEqual(override.read_bytes(), original + b"\n\n" + routing.BLOCK)
            self.assertFalse((home / ".codex/AGENTS.md").exists())
            self.assertEqual(len(list(home.rglob("*.md"))), 5)

    def test_edited_block_stops_before_writes(self):
        with TemporaryDirectory() as tmp, redirect_stdout(io.StringIO()):
            home = Path(tmp).resolve()
            file = home / ".gemini/GEMINI.md"
            file.parent.mkdir()
            file.write_bytes(routing.MARK + b"personal edits")
            with self.assertRaises(ValueError):
                routing.install(home, True)
            self.assertFalse((home / ".codex").exists())
