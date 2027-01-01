"""Synthetic runtime archive, no network. Run from the repository root:
python -B -m unittest portable/test_build_portable.py
"""
import hashlib
from pathlib import Path
import re
import sys
import tempfile
import unittest
from unittest.mock import patch
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_portable as b

class Portable(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.app = self.tmp / "app"
        for name in b.APP_FILES:
            path = self.app / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes((b.ROOT / name).read_bytes())
        self.runtime = self.tmp / "embed.zip"
        with zipfile.ZipFile(self.runtime, "w") as z:
            for name in ("python.exe", "python313.zip", "python313._pth", "LICENSE.txt"):
                z.writestr(name, name)
        digest = hashlib.sha256(self.runtime.read_bytes()).hexdigest()
        pin = patch.object(b, "RUNTIME_SHA256", digest)
        pin.start()
        self.addCleanup(pin.stop)

    def build(self, name="out.zip"):
        return b.build(self.runtime, self.tmp / name, self.app)

    def test_contents_are_an_explicit_list(self):
        # Local history, caches and stray files must never reach a download.
        for name in (".local/queue.db", "__pycache__/engine.pyc", "notes.txt", ".env"):
            path = self.app / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("private")
        with zipfile.ZipFile(self.build()) as z:
            names = set(z.namelist())
        runtime = {"python.exe", "python313.zip", "python313._pth", "LICENSE.txt"}
        self.assertEqual(names, {"CenterStage/" + n for n in b.APP_FILES} |
                         {"CenterStage/runtime/" + n for n in runtime})

    def test_bundled_python_is_found_first_and_imports_the_app(self):
        with zipfile.ZipFile(self.build()) as z:
            launcher = z.read("CenterStage/Open CenterStage.cmd")
            paths = z.read("CenterStage/runtime/python313._pth").decode().split()
        self.assertEqual(launcher.count(b"\n"), launcher.count(b"\r\n"))
        lines = launcher.decode().splitlines()
        self.assertLess(lines.index('set "PATH=%~dp0runtime;%PATH%"'),
                        lines.index("python -B dispatch.py list"))
        self.assertEqual(paths, ["python313.zip", ".", ".."])

    def test_unexpected_input_is_refused(self):
        with patch.object(b, "RUNTIME_SHA256", "0" * 64), self.assertRaises(ValueError):
            self.build()
        self.assertFalse((self.tmp / "out.zip").exists())
        (self.app / "Open CenterStage.cmd").write_text("python -B dispatch.py list\n")
        with self.assertRaises(ValueError):
            self.build()
        self.assertFalse((self.tmp / "out.zip").exists())

    def test_bundled_pages_link_only_to_bundled_files(self):
        for name in b.APP_FILES:
            if name.endswith(".md"):
                page = b.ROOT / name
                for link in re.findall(r"\]\((?!https?:)([^)#]+)", page.read_text(encoding="utf8")):
                    target = (page.parent / link).resolve().relative_to(b.ROOT).as_posix()
                    self.assertIn(target, b.APP_FILES, f"{name} links to {link}")

    def test_existing_output_is_kept(self):
        (self.tmp / "out.zip").write_text("keep")
        with self.assertRaises(FileExistsError):
            self.build()
        self.assertEqual((self.tmp / "out.zip").read_text(), "keep")

    def test_the_hashed_bytes_are_the_unpacked_bytes(self):
        # Swap the file on disk straight after the first read.
        real, runtime = Path.read_bytes, self.runtime
        def swap(path):
            data = real(path)
            if path == runtime:
                with zipfile.ZipFile(runtime, "w") as z:
                    z.writestr("swapped.exe", "unreviewed")
            return data
        with patch.object(Path, "read_bytes", swap):
            out = self.build()
        with zipfile.ZipFile(out) as z:
            self.assertNotIn("CenterStage/runtime/swapped.exe", z.namelist())
            self.assertIn("CenterStage/runtime/python.exe", z.namelist())

    def test_same_input_gives_the_same_archive(self):
        self.assertEqual(self.build("a.zip").read_bytes(), self.build("b.zip").read_bytes())

if __name__ == "__main__":
    unittest.main()
