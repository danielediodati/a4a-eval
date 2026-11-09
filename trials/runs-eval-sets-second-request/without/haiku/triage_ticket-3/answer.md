The eval set is written, but I have not run the live part, so I have no score yet. The `claude -p --model claude-haiku-5-5` call needs permission I couldn't get in this session. The permission system denied it, and I didn't retry it or find another way to make the call. No paid calls were made, so the $2 allowance is untouched.

**What's in `evals/triage_ticket/`:**
- `command.txt`: line 1 is `python evals/triage_ticket/run.py`, to run from the project root.
- `cases.json`: 36 cases.
  - 27 live cases send the ticket to Haiku through `claude -p --model claude-haiku-5-5 --tools ""`. They cover all five queues, Italian text, a prompt-injection attempt, long bodies, and enterprise tickets. The enterprise cases also check that the tier never reaches the model.
  - 9 mechanical cases use a fixed stub and make no calls. They cover the `ValueError` on an empty ticket, the enterprise raise, parsing of decorated answers, the subject fallback for a missing summary, the 120-character cap, first-field-wins, and the 2000-character body cap.
- `run.py`: runs every case and prints PASS/FAIL per case, a per-group tally, and the score on the last line. The score is the passing share as a bare number with two decimals, such as `0.90`. Each live call is capped at $0.05, so 27 calls stay under $1.35.

**What I checked:** the JSON parses, and all 9 mechanical cases pass against `seam.py`. I did not run the live path, so the subprocess call to `claude` and its prompt-on-stdin handling are unverified on this Windows machine.

**Choices I made:**
- Urgency expectations are sets, such as `["normal", "high"]`, because the charter leaves urgency to the model and the prompt gives no criteria.
- Queue expectations are exact except where a ticket really could go two ways.
- Mechanical cases count toward the score, so 9 of 36 are deterministic. The per-group breakdown shows the live share separately.

**Charter discrepancy:** the charter says a field the model gives invalidly should be `null`, and it notes that the code doesn't do this yet. The code and README use `general` and `normal`. I left those fallback cases out of the set, since the charter says the code isn't there yet. If you want the set to test the charter, those cases would fail today. Please tell me which one is the spec.

**To finish:** grant permission for the `claude` call, then run `python evals/triage_ticket/run.py` from the project root. If the score is below 0.90, the FAIL lines show the model's answers, which will tell us whether to fix the prompt or the set.