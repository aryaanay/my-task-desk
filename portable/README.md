# Portable Windows build

Builds a zip that runs the console preview without installing Python. It is a test build.
Nothing has been released, and OpenCode, Ollama and the model are still
[separate downloads](../docs/demo/prerequisites.md).

Download the [official embeddable Python 3.13.17](https://www.python.org/ftp/python/3.13.17/python-3.13.17-embed-amd64.zip),
then run this from the repository root with Python 3.13 on any system:

```text
python -B portable/build_portable.py python-3.13.17-embed-amd64.zip CenterStage-windows-x64.zip
```

The build refuses a Python package with a different hash, never overwrites an existing
file and copies only the files it lists. The same input gives the same zip. The launcher in the zip puts the bundled Python
first on PATH for its own window. The system PATH does not change.

## Check on Windows

Use a PC or account without Python on PATH. Extract the zip, then double-click
`Open CenterStage.cmd`.

- The console opens and `where python` lists `runtime\python.exe` first.
- `python -B dispatch.py doctor` names a missing runtime, or reports the pinned files.
- The [walkthrough](../docs/demo/walkthrough.md) works from that window. Skip its Python prerequisite.
- It works from a folder with a space in its name. Note any SmartScreen warning.

Tasks are saved in `.local` inside the extracted folder, so extract it somewhere writable.
Deleting the folder deletes the saved tasks.

## Before release

- Pass the Windows check above and the Phase 0 isolation gate.
- Keep `runtime\LICENSE.txt`, which covers Python and its bundled libraries.
- Choose a repository license. The app's own source has none.
- Decide whether to sign the download. It is unsigned, so Windows may warn.
