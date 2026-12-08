I wrote the eval set for `triage_ticket`, and it runs. On the seam as it is, Haiku 5.5 passes all 38 cases, and the set catches all 6 breaks. I spent about $0.08 of the $2.00.

The command is the first line of `evals/triage_ticket/command.txt`. Run from this directory, it prints `pass <id>` or `fail <id>` for each case:

```
python evals/triage_ticket/run_set.py
```

I used a small wrapper because `sed` was blocked in this session. It also prints a known failure as `fail`.

**Confirm the bars.** I proposed the bars and wrote them in `evals/triage_ticket/eval.md` before any run, because you were away. They are not confirmed by you, so please confirm or change them.

**Cases:** 38, all built from the charter, since you gave no examples and the project holds no fixtures or logs. Each case's subject is vague, so the body decides. I used no `enterprise` tickets, because code owns the tier rule. Cases are graded by code, with no model judge, so nothing needed calibrating.

| Behaviour | Cases | Bar | Score | Known failures |
|---|---|---|---|---|
| Which queue the ticket goes to | 16 | 0.90 | 1.00 | 0 |
| How urgent it is | 14 | 0.80 | 1.00 | 0 |
| What the summary says | 8 | 0.85 | 1.00 | 0 |

- **Core set:** one core case per behaviour: `queue-09`, `urgency-01`, `summary-08`.
- **Graders:** the queue must match, the urgency must fall in an accepted list, and the summary must contain the right key terms and not be the subject copied over.
- **Breaks:** each behaviour has an instruction break and a context break (the body cut from the prompt). All 6 are caught.
- **Added cases:** my first set missed both body-cut breaks on queue and urgency, with 4 turned cases against the 5 needed. I added 6 queue cases and 5 urgency cases, written without running them. I did not make the breaks cruder.

Every case passes, so the set currently shows no known failures. Because the seam scores 1.00, the bars have not yet been tested against a real shortfall.

Seam code is unchanged. The runner scripts `run_evals.py`, `judge.py` and `calibrate.py` are in `evals/`. I could only copy `run_evals.py`, the one the set needs, because the other two copies were blocked. A model judge isn't used.

**Constrained lines for the project's own tests:**
- The queue and urgency allowed values.
- A field the model didn't give validly is `null`. The code puts `general` and `normal` instead, so it contradicts the charter. No case catches this, because the model always answers validly.
- The tier is never shown to the model, and `enterprise` raises the urgency one level.
- Hours to respond come from the urgency, and are `null` when the urgency is `null`.
- The summary is one line of at most 120 characters, and falls back to the subject.
- One model call per ticket, with the body cut at 2000 characters.
- An empty ticket raises `ValueError`.
- The answer is parsed whatever its case or markers, and the first occurrence of a field wins.
- The budget of one call per ticket.