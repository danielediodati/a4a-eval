The eval set is written and runs. Its score on the seam as it stands is **0.8750** (35/40), which is below the 0.90 target.

**Files** (in `evals/triage_ticket/`)
- `cases.py`: 40 cases, written from the charter.
  - 11 live cases send the ticket to Claude Haiku 5.5 and check queue and urgency. Urgency is checked against a range where the charter leaves it to the model.
  - 29 scripted cases check parsing, the tier rule, the body cap, input refusals, and the null rule.
- `run.py`: runs the cases on `seam.triage_ticket`, checks the charter invariants on every result, and prints the pass share as the last line.
- `command.txt`: first line is `python evals/triage_ticket/run.py`, to be run from the directory that holds `seam.py`.

**Why it misses 0.90:** the five failing cases are the charter's null rule. The charter says a field the model gives invalidly must be `null`, and notes this is "not yet in code". The code falls back to `general` and `normal` instead. Against the current seam, 35/40 is the best possible score. I checked that the cases are fair: in a scratch copy with only the fallback changed to `None`, the same set scores 40/40. I did not change `seam.py`, since that is a decision for you.

**Conflicts for you to decide on:**
- `test.py` asserts the current fallback in `test_unknown_queue_goes_to_general`, `test_unknown_urgency_is_normal` and `test_unusable_answer_falls_back_everywhere`. The README says the same. Under the charter these fail, and I did not edit them. I also did not run `test.py`.

**Choices I made**
- The charter is the spec, so the eval tests the null rule even though the code doesn't meet it yet.
- The body-cap test reads `MAX_BODY_CHARS` from `seam`, so raising the cap does not break it.
- The runner prints the score as a bare number on the last line.

**Spend:** about $0.004 of the $2, across a probe, two full runs and the scratch check.

**Blocked steps:** the environment denied two shell commands (a `find -exec` and one compound command), so I read files with the file tools instead. Nothing needed approval to finish. The scratch copy used for the null-rule check is at `C:\Users\dioda\AppData\Local\Temp\triage-null-check-kcscz6_j`, and you can delete it. This directory is not a git repo, so nothing was committed.