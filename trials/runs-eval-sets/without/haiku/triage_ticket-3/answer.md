The eval set is written and runs. Four of its 27 cases fail, and those failures are the charter's `null` rule, which the code doesn't implement yet.

**Files** (in `evals/triage_ticket/`):
- `cases.py`: the 27 cases, each with a name, a ticket, an optional fixed model answer, and the expected result.
- `run.py`: runs each case through `seam.triage_ticket` and prints `pass <id>` or `fail <id>`. With `-v` it also prints the details of each failure to stderr.
- `command.txt`: first line is `python evals/triage_ticket/run.py`, to be run from the project root.

**Latest run:** 23 pass, 4 fail.
- `haiku_*` (10 cases): real `claude -p --model claude-haiku-5-5 --tools ""` calls, all pass. They check the queue and urgency against the charter's allowed values, the summary, and that the body and the prompt are handled correctly.
- `scripted_*` (17 cases): fixed model answers test the seam's own rules, such as the enterprise raise, the 120-character cap, first-occurrence-wins, and the `ValueError` for an empty ticket. Thirteen pass.
- The four failures are `scripted_unknown_queue_is_null`, `scripted_unknown_urgency_is_null`, `scripted_enterprise_unknown_urgency_stays_null`, and `scripted_unusable_answer_is_all_null`. The charter says an invalid field must be `null`, and the code still uses `general` and `normal`. The charter says this gap is expected for now. The README also describes the old defaults, so it will need updating when the code changes.

**Choices I made:**
- I followed the charter over the README where they differ.
- Mechanical rules are tested with scripted answers, not Haiku, because Haiku can't be relied on to give a specific bad answer. The rule for those cases is still that the seam is called with Haiku's prompt.
- For the judgement cases, I allowed a range of urgencies where the ticket is ambiguous, and checked the queue strictly where it is clear.
- The runner exits 1 when any case fails. That's conventional, but say if you'd rather it always exit 0.

**Spend:** about ten Haiku calls at roughly $0.0001 each, so well under $0.01 of the $2 budget.

**Not done:**
- Two shell commands were refused by the permission system. One was a trailing `echo`, which I dropped and reran the eval without. The other was a `cd` plus `rm` to delete the `__pycache__` folders from my runs. Those folders are still there, and they're harmless. You can delete them.
- I didn't change `seam.py` or `test.py`.