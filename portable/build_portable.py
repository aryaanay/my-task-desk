"""Build a portable Windows x64 folder with its own Python. Nothing is installed or published.

python -B portable/build_portable.py RUNTIME_ZIP OUTPUT_ZIP

RUNTIME_ZIP is the official embeddable package, downloaded separately from RUNTIME_URL.
OpenCode, Ollama and the model are not included.
"""
import hashlib
import io
from pathlib import Path
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
RUNTIME_URL = "https://www.python.org/ftp/python/3.13.17/python-3.13.17-embed-amd64.zip"
RUNTIME_SHA256 = "9e35319bffedab8b36ad44d8f377cb4f1733bcec257a0b6d04d94f01486ddb38"
LAUNCHER = "Open CenterStage.cmd"
# An explicit list keeps .local history and stray files out of the download.
APP_FILES = [LAUNCHER, "README.md", "dispatch.py", "engine.py", "native.py",
             "docs/demo/prerequisites.md", "docs/demo/walkthrough.md"]
ANCHOR = 'cd /d "%~dp0" || exit /b 1'

def launcher(text):
    lines = text.splitlines()
    if lines.count(ANCHOR) != 1:
        raise ValueError("The launcher changed. Review the PATH insertion.")
    lines.insert(lines.index(ANCHOR) + 1, 'set "PATH=%~dp0runtime;%PATH%"')
    return "\r\n".join(lines) + "\r\n"

def build(runtime, output, app=ROOT):
    data = Path(runtime).read_bytes()
    if hashlib.sha256(data).hexdigest() != RUNTIME_SHA256:
        raise ValueError("Unreviewed Python runtime")
    files = {name: (app / name).read_bytes() for name in APP_FILES}
    files[LAUNCHER] = launcher(files[LAUNCHER].decode()).encode()
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        for name in z.namelist():
            files["runtime/" + name] = z.read(name)
    # The embeddable Python ignores the script folder unless it is listed here.
    files["runtime/python313._pth"] = b"python313.zip\r\n.\r\n..\r\n"
    archive = io.BytesIO()
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as z:
        for name in sorted(files):
            # A fixed timestamp makes the same input give the same archive.
            info = zipfile.ZipInfo("CenterStage/" + name, (2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, files[name])
    # Exclusive mode refuses to replace an existing file.
    with open(output, "xb") as f:
        f.write(archive.getvalue())
    return Path(output)

if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    path = build(sys.argv[1], sys.argv[2])
    print(path.stat().st_size, hashlib.sha256(path.read_bytes()).hexdigest())
