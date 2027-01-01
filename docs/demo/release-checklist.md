# Clean-machine and recording checklist

Copy this list into the PR or issue for each attempt and fill in the results there.
Leave out user names, local paths, and session or task IDs.

An item passes only if someone saw it happen. Write "not run" for anything skipped.

## 1. Clean Windows machine

Use a Windows x64 PC or account that has never had CenterStage, OpenCode or Ollama.
Installing the runtimes needs the PC owner's approval.

Record first: commit SHA, Windows edition and build, `python --version`, total memory.

| Step | Pass when |
| --- | --- |
| Download the `dev` zip and extract it | `Open CenterStage.cmd` is in the folder |
| Before installing anything, follow "Try it without the model" in the [walkthrough](walkthrough.md) | Both errors name a missing file and both tasks stay queued |
| Follow [prerequisites](prerequisites.md) using only its links | No other file or help was needed |
| Run `doctor` again | `Pinned files present` |
| Run `python -B -m unittest test_dispatch docs/demo/test_walkthrough.py` | All tests pass |
| Double-click `Open CenterStage.cmd` | The console opens and stays open. Note any Windows warning. |
| Follow the [walkthrough](walkthrough.md) | All three tasks finish and each has a verdict |
| Restart the PC, then run `open EQUATION_ID` | The saved answer prints |
| Run `open EQUATION_ID --tui` | The saved session appears. Note how to exit. |
| After closing, check Task Manager | No `opencode.exe` or `ollama.exe` was left by a task |
| Delete the CenterStage folder | Tasks and their sessions are gone. Runtimes and the model remain. |

Also note how long each task took. The storyboard needs it for time cuts.

## 2. Before recording

- [ ] Part 1 passed on the commit being recorded
- [ ] Video length and hosting rules confirmed on Devpost
- [ ] Fresh copy of the source, with an empty `list`
- [ ] Prompt shortened, notifications off, other windows closed
- [ ] Text readable at 1080p

## 3. Takes

- [ ] The flagged answer shown is actually wrong, not "forty-two" in words
- [ ] The passing answer shows `answer-42`
- [ ] The writing task shows `unchecked`
- [ ] The session reopens after the terminal was closed
- [ ] Time cuts are captioned, and the number of takes is noted

## 4. Before publishing

- [ ] No user name, path, notification or private data in any frame
- [ ] Narration matches what is on screen
- [ ] Limits are stated: console preview, synthetic prompts, isolation status
- [ ] Every team member has approved the video
