The eval set for `triage_ticket` is written and runs. Its command is on the first line of `evals/triage_ticket/command.txt`: `python evals/lines.py`. It runs every case and prints `pass <id>` or `fail <id>` on separate lines. The runner's own report goes to stderr. `seam.py` is back as I found it.

I couldn't ask you to confirm the bars, since you were away. I proposed them and fixed them in `eval.md` before the first run, so please check them. I spent $0.056 of the $2.00.

**Cases:** 42, all built from the charter, since the project holds no examples or fixtures. There are 12 on queue, 12 on urgency and 18 on summary. Three are marked core: `tt-q08`, `tt-u09` and `tt-s07`. Each case calls Haiku 5.5 through `claude -p --model claude-haiku-5-5 --tools ""`. The tier is never passed, so the contract rule in code doesn't touch the cases. The run uses k=3 and takes about 3 minutes with 8 workers.

**Grader:** reference comparison only, no model judge, so there is nothing to calibrate. Queue is an exact match, urgency an accepted set of levels, and summary a required-words check. All three graders have failed an output.

| Behaviour | Bar | Score on the seam now | Break |
|---|---|---|---|
| Which queue the ticket goes to | 0.85 | 1.00 | caught: model shown only two queues (7 losses, 0 gains) |
| How urgent it is | 0.80 | 0.92 | caught: model shown only low and normal (6 losses, 0 gains) |
| What the summary says | 0.80 | 0.94 | caught: summary asked as a four-word title (6 losses, 0 gains) |

The whole set scores 0.9524.

- **Summary break:** the first two summary breaks were missed because the model kept the details. I added 9 detail cases (`tt-s10` to `tt-s18`), which the title break turns to fail. The second break was a different, stronger one, not a cruder version of the first.
- **Failing cases:** `tt-u07` (a double charge with "no rush") and `tt-s13` (a misdelivered parcel) fail on the seam as it is. I left them unchanged.
- **Timeout:** one `claude -p` call timed out in a run, and its case still passed on the other two repeats.
- **Contradictions with the charter:** none of the 42 cases fail because of one. The null-instead-of-default line is a constrained line, and the code still defaults to `general` and `normal`.

**Constrained lines for the project's own tests:**
- queue and urgency are from fixed lists
- an invalid field is `null`, never a default (code still defaults)
- the tier never reaches the model, and code raises `enterprise` one level
- response hours are 72, 24, 8 or 1, and `null` when the urgency is `null`
- the summary is one line of at most 120 characters, falling back to the subject
- one model call, with the body cut to the cap
- an empty ticket raises `ValueError`, and the answer is parsed whatever its case, markers or order
- the budget of one call per ticket

I copied only `run_evals.py` into `evals/`, since no judge is used. `lines.py` is a small wrapper I wrote so the runner's output becomes the pass/fail lines.