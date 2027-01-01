# Download prerequisites

What a second Windows machine needs to run the current preview. There is no
installer yet. Everything below is a manual setup from public downloads, and
none of it needs the original developer's files.

You need Windows x64, Python 3.13 on PATH as `python`, 2048 MiB of free memory
at launch and about 6 GB of free disk (roughly 4 GB after deleting the archives).
Port 11449 must be free while tasks run.

## 1. Source

Use the `dev` branch. GitHub's default download gives you `main`, which predates
the CenterStage name and has no `Open CenterStage.cmd`.

[Download dev as a zip](https://github.com/aryaanay/centerstage/archive/refs/heads/dev.zip)
and extract it, or run `git clone -b dev https://github.com/aryaanay/centerstage`.

## 2. Pinned runtimes and model

`native.py` accepts exactly three files. Any other build is refused.

| File | Get it from | SHA256 of the installed file |
| --- | --- | --- |
| `%LOCALAPPDATA%\Sidequest\OpenCode\opencode.exe` | [OpenCode 2.6.4, opencode-windows-x64.zip](https://github.com/anomalyco/opencode/releases/download/v2.6.4/opencode-windows-x64.zip) | `4731e1ebaa0bd111c0bc746c0e1336606f438a83a06d9ab727b8402810793ef7` |
| `%LOCALAPPDATA%\Programs\Ollama\ollama.exe` | [Ollama 0.40.26, ollama-windows-amd64.zip](https://github.com/ollama/ollama/releases/download/v0.40.26/ollama-windows-amd64.zip) (1.8 GB) | `7d8d05b2dad1811fe0b4a7a5b9372e78f8775e74233d99c635ebd0586bba625e` |
| `%USERPROFILE%\.ollama\models\manifests\registry.ollama.ai\library\qwen2.5\1.5b` | `ollama pull qwen2.5:1.5b` with Ollama 0.40.26 (1 GB) | `f2b0a490f661d58f20c4b98e5797ecf55e6e96293a88b71e96e7cc389f658f7e` |

- Take `opencode-windows-x64.zip`, not the `-baseline` zip. The baseline build has
  a different hash and is refused.
- Extract the whole Ollama zip, so that `lib\ollama` sits beside `ollama.exe`.
  `doctor` names `llama-server.exe` if it is missing. It does not check the other
  files in `lib`. If `doctor` passes but tasks fail after a minute or more with
  `Native failure (exit 1)`, extract the whole zip again.
- If Ollama is already installed, stop and check its version first. Do not extract
  over it. A later Ollama release will not match the pin.
- Leave `OLLAMA_MODELS` unset. CenterStage reads the model from the default folder.

To pull the model, start the server in one PowerShell window:

```text
& "$env:LOCALAPPDATA\Programs\Ollama\ollama.exe" serve
```

Pull from a second window, then close the first:

```text
& "$env:LOCALAPPDATA\Programs\Ollama\ollama.exe" pull qwen2.5:1.5b
```

Continue with the [judge walkthrough](walkthrough.md).

## What was checked, December 31, 2026

| Check | Result |
| --- | --- |
| OpenCode 2.6.4 Windows x64 download matches its pin | Yes |
| Ollama 0.40.26 Windows zip: `ollama.exe` matches its pin | Yes |
| Fresh model pull with Ollama 0.40.26 (Linux build) matches the manifest pin | Yes |
| 13 existing unit tests from a clean copy of `dev` at beb2e42 | Pass on Linux with stand-ins for `msvcrt` and the listener check |
| Queue, dispatch, verification and session export with the same three versions | Works on Linux with stand-ins for the Windows-only calls |
| Walkthrough test and `doctor` on the original Windows machine | Pass, reported by Codex in issue 1 and PR 5 |
| Any step on a clean Windows machine | **Not done** |
| `OllamaSetup.exe` instead of the zip, or the publishers' code signatures | **Not checked** |

The Linux runs show that the files are obtainable and work together. They say
nothing about the Windows launcher, process controls or isolation.

## Before a packaged download

- Complete part 1 of the [release checklist](https://github.com/aryaanay/centerstage/blob/dev/docs/demo/release-checklist.md) on clean Windows.
- Decide what to bundle. OpenCode and Ollama carry MIT licenses and the
  model ships with Apache 2.0. The Ollama zip also contains separate notices, including
  llama.cpp and its vendored code. Ship the notices with anything redistributed.
- Choose a license for this repository. It has none today.
