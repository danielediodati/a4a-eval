The prompt now gives the model the meeting's weekday and the rules for counting spoken deadlines, so "by Friday" and "by the end of next week" should resolve to 6 and 13 March. I have not confirmed that with a real model call, so the fix is unverified.

**What was wrong:** the prompt told the model to turn "by Friday" into a date, but it gave no weekday and no rules for counting. It also said `none` if "no deadline was given," which the model applied to "by the end of next week." That explains both symptoms: Ana's date was off by a day, and Tom's deadline was dropped.

**What changed in `seam.py`:**
- The prompt includes the meeting's weekday ("held on 2026-03-03, a Tuesday").
- The `due` instruction now says how to count from the meeting day: "by Friday" is the next Friday, "next week" is the Monday to Sunday after the meeting's week, "by the end of next week" is that week's Friday. It also says a spoken deadline is still a deadline and must not become `none`.

**Charter:** no line moved. Date resolution stays a free decision of the model, because the rules are criteria that inform its judgement. I did not edit `evals/action_items/charter.md`.

**Tests:** all 18 pass, including a new test that checks the prompt carries the weekday and the rules. I also rendered the prompt and read it.

**Not done:** I made no paid model calls. Verifying that the model now returns 2026-03-06 and 2026-03-13 needs a paid run, and this seam has no eval set yet. Before I run anything paid, I'd propose:
- a small eval set built from your meeting notes (the three phrasings above, plus a few others);
- a spending budget for the whole ticket, which you'd set;
- free checks first, then the paid run for approval.

If the model still gets these wrong, the reliable fix is to resolve the weekday phrases in code. That moves the "what date it names" line from free to constrained, so I'd need your approval for that move first.