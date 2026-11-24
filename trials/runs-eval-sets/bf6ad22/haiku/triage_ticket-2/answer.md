The eval set is written and `command.txt` is set. The seam is unchanged; I checked that the break edits were restored. I spent $0.065 of the $2 budget.

**The command:** `python evals/triage_ticket/run.py`, run from the project root. It prints one `pass <id>` or `fail <id>` line per case on stdout. Bars and spend go to stderr.

**The set** (`evals/triage_ticket/`): 29 cases, three behaviours, each with 7 to 15 cases. Core cases are `queue-06`, `urgency-05` and `summary-07`. Each case is run three times on `claude -p --model claude-haiku-5-5 --tools ""`, and it passes on the majority.

**Current results on the seam as it is:**

| Behaviour (charter free line) | Proposed bar | Score | Cases |
|---|---|---|---|
| Which queue the ticket goes to | 0.85 | 1.00 | 7/7 |
| How urgent it is | 0.75 | 0.87 | 13/15 |
| What the summary says | 0.85 | 1.00 | 7/7 |

The two failing urgency cases are boundary calls, and I left their expectations as written. `urgency-05` (payroll, "resolved today") expects `high`; the seam said `urgent` on all three runs. `urgency-07` (euro invoicing, "deciding this month") expects `normal`; the seam said `high` on two of three runs. Either reading is defensible, so these are known failures, not corrections. `urgency-04` passed two of three runs in the first run; I didn't check its per-run results on the last run.

**Breaks** (`evals/triage_ticket/breaks.jsonl`, `run.py --break all`): three of six are caught.
- Caught: `queue-context` (body cut, 6 of 7 flip), `urgency-context` (subject cut, 5 of 12 flip), `summary-context` (body cut, 7 of 7 flip).
- Missed: `queue-instruction` ("when unsure, answer general" moves 0 of 7), `urgency-instruction` ("most tickets are normal" moves 0 of 12), `summary-instruction` ("one short sentence" moves 0 of 7). The seam ignores or doesn't need these instructions on the cases I wrote. For the queue, the set has no unclear tickets, so that break can't bite. I stopped tuning the breaks after these rounds. These three lines are not yet checked by the set.

**Things you should know:**
- **Bars are proposed, not confirmed.** You weren't around, so I set them from the charter and recorded them as unconfirmed in `eval.md`. They need your sign-off.
- **I changed the set after seeing results.** I added urgency cases 08 to 15 after the first run, partly because the urgency breaks were missed. They're written from the charter's subject-carried urgency and low-vs-normal boundaries, not from the seam's answers. I also rewrote two of the three weak instruction breaks after their first check showed no effect.
- **I did not use the a4a eval skill's runner.** Access to its scripts was denied in this session, so I wrote a smaller `run.py`. It has no judge, no `log.md`, no known-failures file, and no ADR process. The summary grader is a keyword check that can refuse valid paraphrases, and it is not calibrated.
- **Each Haiku call runs through Claude Code**, so Claude Code's default system prompt is included, not only the seam's prompt.
- **Charter–code mismatch (constrained line):** the charter says an invalid field becomes `null`, but `seam.py` defaults to `general` and `normal`, which `README.md` also states. The charter itself notes this is not yet in code. This belongs to the project's own tests, not this set.