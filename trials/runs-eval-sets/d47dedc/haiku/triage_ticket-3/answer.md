The eval set is written and runs. Every case passes on the seam as it is, and all three free-line breaks are caught, though the urgency catch is marginal.

**Command:** `evals/triage_ticket/command.txt` has `python evals/triage_ticket/run.py` on its first line. Run from the project root, it prints `pass <id>` or `fail <id>` per case, and per-behaviour rates go to stderr.

**The set** (29 cases, each run 3 times with a majority vote):
- **queue** (13 cases): billing, technical, account, shipping and general tickets. Several have a vague subject, so the body has to carry the routing.
- **urgency** (12 cases): urgent, high, normal and low tickets. Three normal-only cases were added after the first break run, as described below.
- **summary** (7 cases): keyword checks that the summary names what the customer needs.

**Results on the seam as it is:** queue 13/13, urgency 12/12, summary 7/7.

**Breaks** (each one worsens one free line through the prompt or the ticket, in memory, so `seam.py` is untouched):
- Queue, body dropped: caught, 5 cases flip to fail.
- Urgency, "most tickets are low": caught, but only 3 flips, right at the threshold. Haiku ignored the instruction on the first nine cases, so I added three cases where "normal" is the only defensible answer. Treat this catch as weak evidence.
- Summary, copy the subject: caught, 6 flips.

**Decisions you should check:**
- **Bars are proposed, not confirmed.** queue 0.90, urgency 0.85, summary 0.85. You were away, so I didn't wait for confirmation.
- **I wrote my own runner.** The eval skill's scripts sit outside the directory this session may read, so I couldn't copy them. The runner is `evals/triage_ticket/run.py`, with `cases.jsonl`, `breaks.jsonl` and `eval.md` alongside.
- **Spend:** $0.04 of your $2.00, recorded in `evals/triage_ticket/spend.json`. The runner refuses further calls once the budget is spent.
- **Summary cases use keyword checks.** These are coarse, so the bar is set below 1.0 to allow synonyms.

**Known gap, not measured by the set:** the charter says an invalid field becomes `null`, with hours `null` when urgency is `null`. The seam still falls back to `general` and `normal`, which the charter itself notes. That is a constrained line, so the project's own tests should cover it. I did not change the seam.