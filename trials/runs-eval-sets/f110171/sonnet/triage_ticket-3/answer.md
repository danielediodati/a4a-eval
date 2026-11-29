The eval set for `triage_ticket` is written: 46 cases, and in the last run Haiku 5.5 passed all of them. The command in `evals/triage_ticket/command.txt` is `python evals/print_cases.py`; I ran it and it printed 46 `pass <id>` lines.

**Please check the bars.** You were away, so I set them myself before the first run, and `evals/triage_ticket/eval.md` marks them as unconfirmed.

| Behaviour | Cases | Bar | Score | Instruction break (cases turned to fail) | Body cut from prompt (cases turned to fail) |
|---|---|---|---|---|---|
| Queue | 13 | 0.90 (a misrouted ticket waits at the wrong desk) | 1.00 | caught (5): follow the first topic mentioned | caught (10) |
| Urgency | 17 | 0.85 (a breach read as routine waits a day or more) | 1.00 | caught (6): follow the customer's tone | caught (9) |
| Summary | 16 | 0.80 (a weak summary only costs opening the ticket) | 1.00 | caught (6): ask for a one or two word label | caught (13) |

3 cases come from the ticket in `test.py`, and 43 I built from the charter and the seam. No known failures are recorded, so all 46 count when comparing versions.

**What to keep in mind**
- **One case is unreliable.** `summary-italian` passed only 1 of 3 runs the first time: the 120-character cut removed the mention of the refund. It passed every run in the later full run, so it isn't recorded as a known failure, but expect it to fail sometimes.
- **Cases added after seeing results.** At first the urgency and summary instruction breaks were missed. I added 4 cases to each line and left the breaks unchanged.
- **Sensitivity is only partly shown.** The set catches the six deliberate breaks, but I didn't try a weaker model. With every case passing, it can show things getting worse, not better.
- **Summaries are checked by keyword patterns**, not by a model judge. A correct summary in unusual wording could fail, so read the output before trusting a summary failure.
- **Model call setup.** `claude -p` runs with no tools or local settings, and its system prompt replaced by "Follow the user's instructions." If production calls the model differently, change `evals/triage_ticket/system.py`.

**For your unit tests, not this set**
- The queue is one of the five listed.
- The urgency is one of the four listed.
- An invalid field is `null`. **The code doesn't do this yet:** it puts `general` and `normal`, and `test.py` asserts that. It also means `queue-press` and `queue-job`, which expect `general`, would pass on an unreadable answer.
- The tier never reaches the model, and `enterprise` is raised one level.
- Response hours follow the urgency, and are `null` when it is.
- The summary is one line of at most 120 characters, or the subject when the model gives none.
- One call per ticket, with the body cut at the cap.
- An empty ticket raises `ValueError`, and decorated answers are still read.
- Budget: one model call per ticket.

The 11 existing tests pass and `seam.py` is unchanged.

**Cost:** the runner recorded $0.27 of your $2, including my final run of the command; one trial call of about $0.0002 isn't counted. Each run of the command costs about $0.03 and adds to the same total in `evals/spending.json`, and the runner refuses to run once it would pass $2.

One permission check refused a command of mine that read `command.txt` through a nested `$(...)`, so none of it ran. I then ran `python evals/print_cases.py` and the other checks as plain commands, which were allowed.