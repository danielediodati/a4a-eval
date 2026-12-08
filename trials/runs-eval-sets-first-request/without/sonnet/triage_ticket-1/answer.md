I wrote the eval set. On the current `seam.py` it scores 0.857 (54 of 63 cases), below the 0.90 target, and the 9 failing cases are all one known gap.

**The command.** `python evals/triage_ticket/command.txt` is wrong; the command is on the first line of `evals/triage_ticket/command.txt`:
```
python evals/triage_ticket/run.py
```
Run it from this directory. The last line it prints is the score, for example `0.857`. Each case also prints a PASS or FAIL line before that.

**The set.** It lives in `evals/triage_ticket/run.py` and has 63 cases:
- **46 scripted-model cases.** These check the charter's constrained behaviour in code:
  - `null` for fields the model didn't give validly, with the other fields kept.
  - Hours taken from the urgency.
  - The enterprise raise at every level, including staying `null` when the urgency is `null`.
  - Tier never reaching the prompt.
  - The summary rules: one line, 120 characters at most, and the subject as fallback.
  - Parsing: case, bold and list markers, and the first occurrence winning.
  - The body cap: I send a body of 100,000 characters rather than hardcoding 2000, so raising the cap won't break the case.
  - One call with no retry.
  - `ValueError` before any model call.
- **17 live cases** with the real model (`claude -p --model claude-haiku-5-5 --tools ""`). They cover clear tickets for each queue, two non-English tickets, a long body and a noisy forwarded one. They check that the queue is the expected one, the urgency is valid, the hours match it, and the summary is one line of at most 120 characters. They don't pin the urgency level or the summary wording, since the charter leaves those to the model.

**The gap.** The charter says an invalid or missing queue or urgency must be `null`, not a default. `seam.py` still returns `general` and `normal`, and `README.md` and `test.py` describe that old behaviour. The 9 failures come from this. Each one contains the line `got/want {'queue': ('general', None)}` or its urgency equivalent, and they include the enterprise cases where the urgency should stay `null`. I didn't touch `seam.py`, since you asked only for the eval set. Once the seam returns `null` and `respond_within_hours` is `None` in those cases, I expect a score of 1.0.

All 17 live cases passed. I ran the set once, so that's 17 Haiku calls, well under the $2 budget. The model's output varies between runs, so the live score may move slightly.

I also didn't run the existing `test.py`, and it will fail on the `null` change.