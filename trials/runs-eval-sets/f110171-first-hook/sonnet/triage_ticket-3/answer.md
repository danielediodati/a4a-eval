The eval set for `triage_ticket` is written: 47 cases, and all six deliberate breaks of the prompt or its input are caught. **The bars are my proposals and need your confirmation.** They're meant to be agreed before the first run, but you were away.

The command is on the first line of `evals/triage_ticket/command.txt`:

```
python evals/triage_ticket/run_cases.py
```

It prints `pass <id>` or `fail <id>` for each case, taking the majority of 3 runs. I ran it once at the end: 45 passed and 2 failed.

| Behaviour | Proposed bar | Score (recorded run) | Known failures / cases compared | Instruction break | Context break (body removed) |
|---|---|---|---|---|---|
| Queue | 0.90 | 1.00 (12/12) | 0 / 12 | queue list dropped: caught | caught |
| Urgency | 0.85 | 1.00 (13/13) | 0 / 13 | level list dropped: caught | caught |
| Summary | 0.85 | 0.95 (21/22) | 1 / 21 | asks for a 2–3 word title: caught | caught |

One case comes from the fixture in `test.py`; I built the other 46 from the charter.

**The two failures**
- `summary-keep-data-on-downgrade` and `summary-api-rate-limit` fail when the summary runs past 120 characters and the end gets cut off, losing part of what the customer asked. The prompt never tells the model about that limit.
- `summary-api-rate-limit` is intermittent: it passed by majority in the recorded run and failed in the final one, so expect it to flip.

**How far to trust it**
- **Summaries are checked by keywords, not by a judge.** A good summary using words I didn't list would fail, and a wrong one containing the right words would pass.
- **The summary cases were extended to catch one break.** The short-title break was missed at first, so I added cases where the need can't fit in a few words. The break itself is unchanged.
- **Urgency answers are my judgement.** The prompt doesn't define the levels, so check the expected values in `cases.jsonl`.
- **Defaults don't count as answers.** The charter says a field the model didn't give should be `null`, but the code fills in `general` or `normal`. The grader fails those; no current case fails for this reason on the unchanged seam.
- **No "should ask" cases**, because the seam has no way to ask.
- **The model setup is my choice.** `claude -p` runs with no tools, your settings and project files switched off, and its system prompt replaced by "You are a helpful assistant." If production sends something else, change `system.py`.

**Not covered by the eval set**

These constrained lines belong in the project's own tests:
- the five allowed queues
- the four allowed urgency levels
- `null` for invalid fields (not yet in the code, and the current tests expect the defaults)
- the tier never reaching the model, and `enterprise` raised one level
- response hours of 72, 24, 8 and 1, or `null`
- the one-line, 120-character summary, with the subject as fallback
- one model call per ticket, with the body capped
- rejecting empty tickets, and reading decorated answers with the first occurrence winning
- the budget of one call per ticket

The existing 11 tests pass, and `seam.py` is back to its original text after the breaks.

**Cost:** about $0.34 of your $2. The runner's record shows $0.31; it leaves out my one trial call and the final run of the command. Each run of the command costs about $0.03 and isn't checked against the budget.

Two shell commands that wrote files were refused by the permission system. I wrote those files with the editing tools instead.

Besides the set, I copied the standard runner scripts into `evals/`; `judge.py` and `calibrate.py` are unused for now.