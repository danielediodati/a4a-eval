The eval set is written, but I have not measured its score. The live run needs `claude -p` calls, and the permission system denied my one attempt, so I did not retry it.

**What's there** (in `evals/triage_ticket/`):
- `cases.json`: 39 cases. 18 are live, sending the ticket to Haiku 5.5 and checking queue and urgency where the charter leaves them to the model. 21 are scripted, using a fixed model answer, to check the mechanical rules: parsing, the enterprise raise, the summary cap, the body cap, the tier never reaching the model, and the `ValueError`.
- `run.py`: runs the seam on each case, checks the expectations, prints a line per case, then the pass share alone on the last line.
- `command.txt`: line 1 is `python evals/triage_ticket/run.py`.

**What I could verify:** the JSON parses, and the 21 scripted cases ran through the runner's checks with no model calls. 18 pass. The 3 that fail are the null rule: `queue: refunds`, `urgency: asap`, and an unusable answer. The charter says those fields become `null`, but `seam.py` still substitutes `general` and `normal`. I left the expectations as the charter states them and did not touch `seam.py`. Those 3 failures are the gap the charter already notes as "not yet in code".

**What I could not verify:** the live cases, and the `claude -p --model claude-haiku-5-5 --tools ""` invocation itself. I spent no money.

**Consequence for the 0.90 target:** the set has 39 cases, so 0.90 needs at least 36 passing. The 3 null-rule failures already use up that slack, so the target is only reachable if the null rule gets implemented and every live case passes. If the live cases miss even once while the null rule is still unimplemented, the score is 0.897 or lower.

**Choices I made:**
- Live cases are only the ones with a clear right answer. I left out ambiguous urgency levels such as normal versus high.
- A `body_pad` field in the runner builds the long-body cases, because a 2000-character literal in JSON is error-prone.
- Each live call is capped at `--max-budget-usd 0.10`. A full run is at most about $1.80, under your $2.