# Devpost entry draft

Draft only. The team submits, after everyone listed has approved the text. It describes
the console preview. Update it if the desktop app or isolation work lands first.

**Name:** CenterStage

**Tagline:** Run AI tasks on your own PC and see which answers were actually checked.

## Inspiration

_Team to write, in your own words._

## What it does

CenterStage queues short AI tasks and runs them one at a time on a Windows PC, using
OpenCode with a small Qwen model through Ollama. There is no hosted fallback.

It keeps "the run finished" separate from "the answer is right". A math answer that
fails its check is marked `review`, even though the run succeeded. Writing has no automatic
check, so it is marked `unchecked`. You can reopen a result later in OpenCode, and
CenterStage first confirms that the saved session matches the saved answer.

## How we built it

The app is Python's standard library and SQLite. A queue records every status change.
One worker launches OpenCode and Ollama with pinned file hashes and no inherited
credentials, and configures OpenCode to deny tools. The worker accepts a result only when the event
sequence is complete and the exported session matches it.

## Challenges

- A small model gets simple arithmetic wrong, and a run that succeeds technically says
  nothing about that.
- Checks can be wrong too. An early version rejected correct answers because of their
  wording. _Keep only if PR 6 is merged._
- Process controls are not isolation. A test child process could still read a neighboring file
  and reach another local port. Windows AppContainer work is in progress.

## What's next

OS-level isolation, then a desktop app that installs without Python or a terminal.

## Built with

Python, SQLite, OpenCode, Ollama, Qwen2.5 1.5B

## Credits and disclosure

- The OpenCode adapter is adapted from
  [Sidequest](https://github.com/aryaanay/Sidequest/blob/59d24f7/localchat.py), with its owner's permission.
- OpenCode and Ollama are MIT licensed. The Qwen2.5 1.5B model ships with Apache 2.0.
- Albilich influenced the design. No code from it is used.
- Codex and Claude helped write code, tests and documentation.

## Team to confirm before submitting

- [ ] Full [rules](https://syntax-hacks-2026.devpost.com/rules) read by a person. The page refuses automated access.
- [ ] Everyone is eligible and added to the Devpost project
- [ ] When the Sidequest code was written, and whether the rules allow reusing it
- [ ] How AI assistance must be disclosed
- [ ] Video length, hosting and required links
- [ ] Repository license chosen, if the rules require one
- [ ] Deadline: January 17, 2027, 5 PM Eastern
