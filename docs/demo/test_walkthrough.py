"""Keep the judge walkthrough in step with the CLI. Mock adapter, no model or network.

Run from the repository root on Windows: python -B -m unittest docs/demo/test_walkthrough.py
"""
import contextlib
import io
from pathlib import Path
import re
import shlex
import sys
import tempfile
import unittest
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
import dispatch
import engine
import native

ANSWERS = {engine.MATH: "Sixty-nine.", engine.EQUATION: "The result of 6 * 7 is 42.",
           engine.WRITE: "A puffin grins into the wind."}
VERDICTS = {engine.MATH: "review", engine.EQUATION: "answer-42", engine.WRITE: "unchecked"}

class Mock:
    def ready(self):
        return True
    def run(self, task, root, cancelled, seen):
        seen("ses_mock" + task.id)
        return engine.Result(ANSWERS[task.prompt], "msg_mock", "mock")

def commands(fence="powershell"):
    text = (HERE / "walkthrough.md").read_text(encoding="utf8")
    blocks = re.findall(rf"^```{fence}\n(.*?)^```", text, re.M | re.S)
    return [line.split("dispatch.py ", 1)[1] for block in blocks
            for line in block.splitlines() if line.startswith("python -B dispatch.py ")]

class Walkthrough(unittest.TestCase):
    def test_commands_run_in_order(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            queues = []
            real = engine.Queue
            def queue(path):
                queues.append(real(path))
                return queues[-1]
            patches = [patch.object(dispatch, "ROOT", root), patch.object(engine, "Queue", queue),
                       patch.object(native, "check"), patch.object(native, "fence"),
                       patch.object(native, "free_mb", return_value=4096),
                       patch.object(native, "OpenCode", Mock),
                       patch.object(native, "profile", return_value={}),
                       patch.object(native, "reopen", side_effect=lambda r, s, answer, *a: answer),
                       patch.object(native.sp, "call", return_value=0)]
            with contextlib.ExitStack() as stack:
                for item in patches:
                    stack.enter_context(item)
                ran = commands()
                self.assertTrue(ran)
                ids = {}
                for line in ran:
                    for name, key in ids.items():
                        line = line.replace(name, key)
                    out = io.StringIO()
                    with patch.object(sys, "argv", ["dispatch.py", *shlex.split(line)]), \
                         contextlib.redirect_stdout(out):
                        self.assertIn(dispatch.main(), (None, 0), line)
                    for task in queues[-1].tasks():
                        name = {engine.MATH: "MATH_ID", engine.EQUATION: "EQUATION_ID",
                                engine.WRITE: "WRITING_ID"}.get(task.prompt)
                        self.assertIsNotNone(name, "Prompt is not one the walkthrough explains")
                        ids[name] = task.id
                    if line.endswith("--tui"):
                        native.sp.call.assert_called_once()
                        native.sp.call.reset_mock()
                tasks = queues[-1].tasks()
                verbs = {line.split()[0] for line in ran}
                verdicts = {t.prompt: t.verification for t in tasks}
                for q in queues:
                    q.db.close()
        self.assertLessEqual({"doctor", "demo", "add", "run", "list", "show", "open"}, verbs)
        self.assertEqual(verdicts, VERDICTS)

    def test_without_the_model(self):
        # The fallback steps must never produce an answer or lose a task.
        ran = commands("text")
        self.assertEqual([line.split()[0] for line in ran],
                         ["doctor", "demo", "list", "run", "list", "cancel", "show"])
        missing = FileNotFoundError("Missing runtime")
        with tempfile.TemporaryDirectory() as tmp:
            q = engine.Queue(Path(tmp))
            self.addCleanup(q.db.close)
            with patch.object(engine, "Queue", return_value=q), patch.object(native, "fence"), \
                 patch.object(native, "check", side_effect=missing):
                for line in ran:
                    for task in q.tasks():
                        if task.prompt == engine.WRITE:
                            line = line.replace("WRITING_ID", task.id)
                    out = io.StringIO()
                    with patch.object(sys, "argv", ["dispatch.py", *shlex.split(line)]), \
                         contextlib.redirect_stdout(out):
                        if line in ("doctor", "run"):
                            with self.assertRaises(FileNotFoundError):
                                dispatch.main()
                        else:
                            self.assertIn(dispatch.main(), (None, 0), line)
                    if line == "run":
                        self.assertEqual({t.status for t in q.tasks()}, {"queued"})
            self.assertEqual([(t.status, t.answer) for t in q.tasks()],
                             [("queued", ""), ("cancelled", "")])
            q.db.close()

    def test_pins_are_documented(self):
        text = (HERE / "prerequisites.md").read_text(encoding="utf8")
        for path, digest in native.PINS.items():
            self.assertIn(digest, text, path.name)

if __name__ == "__main__":
    unittest.main()
