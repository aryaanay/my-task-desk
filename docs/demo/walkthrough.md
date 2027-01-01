# Judge walkthrough

A synthetic run through the current console preview: a flagged answer, a passing
answer, a writing task and a reopened session. Finish the
[download prerequisites](prerequisites.md) first.

Use synthetic prompts only. OS-level isolation is unfinished, so do not enter
private data. Work in a freshly extracted copy, because each folder keeps its own
queue in `.local`.

## 1. Check the setup

Open PowerShell in the extracted folder.

```powershell
python -B dispatch.py doctor
```

Expect `Pinned files present` and the available memory in MiB. `FileNotFoundError`
means a prerequisite is missing. `Unreviewed version` means a file does not match its pin.

## 2. Queue three tasks

```powershell
python -B dispatch.py demo
python -B dispatch.py add "Calculate 6 * 7. Give the result in digits followed by one short explanation."
python -B dispatch.py list
```

`demo` queues a math question and a writing task. `add` queues the second math
prompt. Copy it exactly, because answers are checked for the two built-in math prompts
only. `list` shows ID, project, status, verification and session. In the commands
below, replace `MATH_ID`, `WRITING_ID` and `EQUATION_ID` with the first,
second and third ID.

## 3. Run them locally

```powershell
python -B dispatch.py run --wait 900
python -B dispatch.py list
```

Tasks run one at a time and stay queued until 2048 MiB is free.

| Task | Likely verification | Meaning |
| --- | --- | --- |
| Math question | `review` | The answer did not pass the check. Read it before relying on it. |
| Writing task | `unchecked` | No automatic check exists for writing. |
| Second math prompt | `review`, sometimes `answer-42` | `answer-42` passed the check. |

The model's wording varies, so your results may differ. `review` does not always mean
wrong. The check wants 42 in digits in a few accepted forms, so a correct
"forty-two", or 42 followed by a longer explanation, is flagged too.

## 4. Inspect and reopen

```powershell
python -B dispatch.py show MATH_ID
python -B dispatch.py show EQUATION_ID
python -B dispatch.py show WRITING_ID
```

`show` prints the prompt, the answer, why it was routed there and every status change.

Close PowerShell, open it again in the same folder, and reopen a saved result:

```powershell
python -B dispatch.py open EQUATION_ID
python -B dispatch.py open EQUATION_ID --tui
```

The first command exports the native OpenCode session, compares it with the
saved prompt and answer, and prints the answer only if they match. The second
does the same, then opens the session in OpenCode. Use that view for reading only.

## If a task does not finish

- `needs_attention` or `failed`: run `show` on it. The last event gives the reason.
- `Waiting for 2048 MiB free`: close other programs and run again.
- Nothing is retried automatically.

## Try it without the model

This shows the queue and its history on a PC with no OpenCode, Ollama or model. It
cannot show an answer, a verdict or a reopened session. Do not present it as a
model run.

Use a fresh copy and replace `WRITING_ID` with the second ID:

```text
python -B dispatch.py doctor
python -B dispatch.py demo
python -B dispatch.py list
python -B dispatch.py run
python -B dispatch.py list
python -B dispatch.py cancel WRITING_ID
python -B dispatch.py show WRITING_ID
```

`doctor` and `run` stop with an error that names a missing file. The second `list` shows both
tasks still `queued`, so nothing was lost or made up. `show` prints the saved
history of the cancelled task.
