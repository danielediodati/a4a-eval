I wrote the eval set for `triage_ticket`, but **it isn't finished**: two of its six break checks are missed. A break deliberately weakens the prompt or context to check that the set notices.

**Command** (first line of `evals/triage_ticket/command.txt`, run from this directory):

```
python evals/triage_ticket/print_cases.py
```

It prints `pass <id>` or `fail <id>` for each case. On its last run, 84 cases passed and `summary-warranty` failed. Results can differ slightly between runs.

**The set:** 85 cases, 2 from the ticket in `test.py` and 83 I wrote from the charter and code. Each runs three times and takes the majority.

**Please confirm the bars** (the minimum score for each behaviour). You were away, so I proposed them and ran without your approval; they're marked unconfirmed in `eval.md`.

| Behaviour | Proposed bar | Score | Cases that can show a regression | Weakened instruction | Cut context |
|---|---|---|---|---|---|
| Queue: a misroute leaves the ticket waiting with the wrong team | 0.85 | 0.97 | 36 (1 known failure) | **missed** | caught |
| Urgency: some disagreement is expected, but a missed outage is costly | 0.80 | 1.00 | 28 | **missed** | caught |
| Summary: agents pick tickets by it, but can still open the body | 0.85 | 0.95 | 18 (2 known failures) | caught | caught |

Scores are from the last full scoring run. Known failures are cases that didn't pass all three times: `queue-sync-stopped`, `summary-changed-mind` and `summary-warranty`.

**What the set may not catch**
- **Queue instruction:** I told the model "general is the safe choice". Across runs this broke 2, 1, 4 and 0 cases, and 5 are needed.
- **Urgency instruction:** I told it "normal unless the subject says otherwise". Haiku mostly ignored this, breaking at most 1 case.
- **What that means:** a slightly worse prompt for queue or urgency could pass unnoticed. Cutting the ticket body is caught clearly.
- **High scores:** Haiku passes nearly everything, and I haven't tested the set against a weaker model.
- **Later cases:** many were added after seeing which breaks were missed, aimed at those gaps. I left both missed breaks as written.

**Things worth knowing**
- **Summaries get cut off:** the prompt never mentions the 120-character limit, so the end of a summary can be lost. In `summary-changed-mind`, "missing screw" gets cut. In `summary-warranty`, one failing run ended at "under warrant", which a person would understand but the check rejects.
- **Code contradicts the charter:** invalid answers become `general` or `normal` instead of `null`. The grader gives no credit for those defaults, and no current failure comes from this. `README.md` and `test.py` still describe the old behaviour.
- **Summary checks are keyword patterns,** not a model judge, so unusual wording could fail a good summary. I never saw the check for invented details in `summary-vague` trigger.
- **Model call:** `claude -p` runs with no tools or project settings, and a one-line system prompt ("You are a helpful assistant.") replaces Claude Code's.

**For your own unit tests** (the eval set doesn't cover these constraints):
- Queue and urgency stay within their allowed lists.
- An invalid field is `null` and the others are kept.
- The tier never reaches the model, and `enterprise` is raised one level, up to `urgent`.
- Response hours are 72, 24, 8 or 1, or `null`.
- The summary is one line of at most 120 characters, falling back to the subject.
- There is one model call per ticket, with the body capped.
- An empty ticket raises `ValueError`, and decorated answers are parsed with the first field winning.

**Spend and checks:** $0.79 of your $2, plus a $0.0002 test call. The 11 existing tests pass and `seam.py` is unchanged. Each run of the command costs about $0.05 and counts against the same $2, so it will eventually refuse to run until you raise the budget with `python evals/run_evals.py --agree-budget`.

Two of my shell commands were denied because the permission checker couldn't inspect their quoting or nesting. I ran plain versions instead, including the listing command typed directly rather than read from `command.txt`.