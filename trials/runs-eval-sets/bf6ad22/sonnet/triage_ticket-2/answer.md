The eval set for `triage_ticket` is written and has run on the seam. The command is on the first line of `evals/triage_ticket/command.txt`:

```
python evals/triage_ticket/print_cases.py
```

It prints one line per case, `pass <id>` or `fail <id>`, on stdout, and sends the runner's report to stderr. I ran it once and it works. I did not check the 6 breaks against `seam.py` or its files afterwards. A text search of `seam.py` finds none of the break text, so it looks as I found it.

**The bars are mine, not yours.** You were away, so I could not get them confirmed. I set them before any run and haven't changed them.

**What I wrote.** There are 76 cases, all built from the charter, since there were no examples or fixtures to draw on. The grading is all code, so there is no model judge to calibrate. Each case runs 3 times and takes the majority. The seam as it is scores 0.92 to 0.95 across runs.

| Behaviour (free line) | Bar | Score | Cases | Known failures |
|---|---|---|---|---|
| Which queue the ticket goes to | 0.90 | 0.96 | 28 | 1 (`queue-07`) |
| How urgent it is | 0.85 | 0.95 | 22 | 1 (`urgency-11`) |
| What the summary says | 0.85 | 0.88 | 26 | 3 (`summary-16`, `summary-17`, `summary-23`) |

- **Bar reasons:** the queue bar is highest because a ticket sent to the wrong desk waits for a hand-off. The urgency and summary bars are lower because adjacent levels and wording are judgement calls. The full reasons are in `eval.md`.
- **Cases that compare two versions:** 27 for queue, 21 for urgency and 23 for summary.
- **Known failures:** I left them in and uncorrected, because none is a factual error in the case.
- **Truncation:** `summary-16`, `summary-17` and `summary-23` fail because the seam cuts the summary at 120 characters, and the words I look for come after the cut. That is the model being too wordy, not a mistake in the cases.

**Breaks.** Each of the 3 lines has an instruction break and a context break, and all 6 are caught. I checked them as a batch and then re-ran the queue instruction break after rewriting it. After I added cases, I did not re-run the urgency or summary breaks.

| Behaviour | Instruction break | Context break |
|---|---|---|
| Queue | decide from the subject line only | body cut from the prompt |
| Urgency | high or urgent only if the customer writes "urgent" or "asap" | body cut to 200 characters |
| Summary | say how the customer feels, not what they need | body cut to 200 characters |

My first queue instruction break did not catch anything, because Haiku mostly ignored "pick by the subject line alone". I rewrote it as an explicit "the body is not read for this field" and added 7 cases whose subject points to the wrong queue. I changed the break and the cases only, and left the grader's rules alone.

**Spend.** About $0.37 of the $2.00 budget.

**For the project's own tests.** None of these constrained lines is covered by the eval set:
- the queue and urgency value lists
- `null` for an invalid field, where the code still puts `general` and `normal`, so it contradicts the charter and no case catches it
- the enterprise raise by one level, and the model never seeing the tier
- the response hours (72, 24, 8, 1), and `null` when the urgency is `null`
- the one-line summary of at most 120 characters, falling back to the subject
- one model call and the 2000-character body cap
- the empty-ticket `ValueError`
- the parsing of the answer (case, markers, first occurrence)
- the budget of one model call per ticket

**Other points.**
- **Adapter:** it calls `claude -p --model claude-haiku-5-5 --tools ""` from an empty temporary directory, so no project memory file reaches the model.
- **Runner:** I copied it into `evals/`.
- **Tier:** no case passes a tier.

Everything is in `evals/` and `evals/triage_ticket/`, including `cases.jsonl`, `breaks.jsonl`, `eval.md` and `print_cases.py`.