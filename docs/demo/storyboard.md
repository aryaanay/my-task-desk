# Video storyboard

Target about two minutes. Confirm the length limit and hosting rules on the
[Devpost rules page](https://syntax-hacks-2026.devpost.com/rules) before recording.
Nothing here has been recorded. Publishing needs team approval.

Record real output from a Windows machine that passes the
[walkthrough](walkthrough.md). Cut waiting time with a visible "time cut" caption.
Never retype, edit or stage an answer.

| Shot | On screen | Say |
| --- | --- | --- |
| 1. Problem, 15 s | Title, then the three queued tasks in `list` | "Local AI tools give you an answer and leave you to work out whether to trust it. CenterStage queues tasks, runs them on this PC and records what was actually checked." |
| 2. Dispatch, 20 s | `run`, time cut, then `list` | "Each task goes to a pinned OpenCode and a small Qwen model through Ollama. There is no hosted fallback." |
| 3. Wrong answer, 25 s | `show MATH_ID`, hold on `answer` and `review` | "Six times seven, and the model said [read the answer]. That's wrong. The run succeeded, and CenterStage still flags the result for review." |
| 4. Correct answer, 15 s | `show EQUATION_ID`, hold on `answer-42` | "This one gave 42 and passed the check." |
| 5. Writing, 15 s | `show WRITING_ID`, hold on `unchecked` | "There's no automatic check for a sentence about a puffin, so it says unchecked. It doesn't claim success." |
| 6. Reopen, 20 s | Close the terminal, reopen it, `open EQUATION_ID --tui` | "After a restart, the original session is still there. CenterStage matches it to the saved answer before opening it." |
| 7. Limits and close, 15 s | README limits section, repository URL | "This is a Windows console preview for synthetic prompts. Isolation from the rest of the PC and a desktop app come next." |

## Getting real takes for shots 3 and 4

The model's answers vary. A rehearsal on December 31, 2026 used the project's queue and
verifier with the pinned versions, on Linux with stand-ins for the Windows-only calls.
Use it for planning, not as footage or a measured success rate.

| Prompt | Runs | Passed the check | Flagged | What was flagged |
| --- | --- | --- | --- | --- |
| Math question from `demo` | 12 | 0 | 12 | 2 right in words ("Six times seven is forty-two."), 4 garbled ("Sixty times seven is forty-two."), 6 plainly wrong ("Seventy-six.") |
| Second math prompt | 10 | 2 | 8 | All 8 gave 42 but added wording the check does not accept |

- **Shot 3:** use a take where the answer is plainly wrong. If it says "forty-two",
  do not call it wrong. Queue `demo` again in a fresh copy and keep the count of takes.
- **Shot 4:** use a take marked `answer-42`. If it is marked `review`, queue the same
  prompt again. In rehearsal this took about five tries per pass. Do not edit the prompt or the verifier to get the shot.
- If a shot took several tries, say so in the caption or description.

## Before recording

- Use a fresh copy of the source, so `list` shows no earlier tasks.
- Hide notifications, the user name in the prompt, and other windows. Run
  `function prompt { "PS> " }` in PowerShell to shorten the prompt.
- Check that text is readable at 1080p.
- Work through the [checklist](release-checklist.md).
- Record the commit SHA, the time cuts and the number of takes.

## Credits for the description

OpenCode, Ollama, Qwen2.5 1.5B, Python and SQLite. The OpenCode adapter is adapted from
[Sidequest](https://github.com/aryaanay/Sidequest/blob/59d24f7/localchat.py) with the
owner's permission. State the AI assistance used, including Codex and Claude, and any
work that predates the hackathon.
