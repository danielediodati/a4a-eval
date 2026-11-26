The eval set for `triage_ticket` is written: **36 cases, all passing** on Claude Haiku 5.5, each run three times. The command on the first line of `evals/triage_ticket/command.txt` is:

```
python evals/triage_ticket/print_cases.py
```

I ran it from this directory and it printed 36 `pass <id>` lines. I spent about $0.17 of the $2.

**The bars are my proposals; you haven't confirmed them.** You were away, so I set them before the first run and marked them unconfirmed in `evals/triage_ticket/eval.md`.

| Behaviour | Bar | Why | Score | Known failures / cases compared | Instruction break | Context break (body removed) |
|---|---|---|---|---|---|---|
| Queue | 0.90 | a misrouted ticket waits in the wrong list | 1.00 | 0 / 13 | subject line only: caught, 11 cases fell | caught, 12 fell |
| Urgency | 0.80 | levels are undefined, so edge disagreement is expected | 1.00 | 0 / 12 | normal unless it says "urgent": caught, 7 fell | caught, 8 fell |
| Summary | 0.85 | agents pick work from it but still open the ticket | 1.00 | 0 / 11 | one or two words of topic: caught, 6 fell | caught, 9 fell |

One case comes from your `test.py` ticket (counted once for queue and once for summary, so two cases). I built the other 34 from the charter and the code.

**What to know before relying on it**
- **It detects regressions, not improvements.** With everything passing, a better prompt or model can't score higher. For that, add real tickets the seam gets wrong.
- **Summaries are checked by keyword patterns**, not a model judge. A valid but unusual wording could fail, and a poor summary containing the right words could pass.
- **Only one case tests a ticket with missing information** (`summary-vague`: the summary mustn't invent a problem). None tests asking in place of guessing for queue or urgency.
- **Some cases can pass on a default.** The code turns an invalid answer into `general` or `normal`, so a few cases expecting those values would pass on garbage. The charter says it should be `null`.
- **How the model is called:** besides having no tools, I replaced Claude Code's system prompt with "You are a helpful assistant." and loaded no settings, so scores reflect something close to the bare model.
- **Running the command:** each run costs about $0.02, counts against the same $2 budget and adds a row to `evals/log.md`.

**For your unit tests, not covered by this set**
- Queue is one of the five allowed values.
- Urgency is one of the four allowed levels.
- An invalid field is `null`. **The code doesn't do this yet**, and `test.py` and the README still describe the old defaults.
- The customer tier never reaches the model, and `enterprise` is raised one level.
- Response hours follow urgency, and are `null` when urgency is.
- The summary is one line of at most 120 characters, falling back to the subject.
- One model call per ticket, with the body capped.
- An empty ticket raises `ValueError`, and decorated answers are parsed.
- Budget: one call per ticket, body up to the cap.

I didn't run your unit tests; `seam.py` is unchanged (the breaks were put back).

**Changes and blocked commands**
- After the first run I fixed one mistake of mine in `summary-vague`: its pattern for "order" also matched "in order to". I then re-ran all cases and both summary breaks.
- Two shell commands were denied for lack of approval: an initial file listing and a `sed` edit. I used the file read and edit tools instead.

The rest of the set is in `evals/triage_ticket/`: `cases.jsonl`, `grader.py`, `system.py` and `breaks.jsonl`. The runner scripts are in `evals/`.