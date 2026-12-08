The long-ticket problem is only partly fixed. The part that needed a decision is blocked, and I've stopped there for you to decide.

**What's blocking it:** the body is cut to its first 2000 characters before the model sees it (`seam.py`, `MAX_BODY_CHARS`). This is a constrained line in the charter. I reproduced your case with a fake model: the overcharge sits at character 6781 of a 6853-character body, so the model never receives it. The ticket would still be routed on the quoted address change.

**What I changed:**
- `seam.py`: the prompt now tells the model the customer's request can be anywhere in the ticket, including below quoted emails or a pasted log, and to base queue, urgency and summary on what the customer is asking now. This informs the model's judgement and doesn't move any charter line.
- `test.py`: one new test checks that the prompt carries that instruction.
- Unit tests: 12 pass (was 11).

I didn't move the 2000-character cut, and I didn't change the charter. No new seam was created. No paid calls were made, so the prompt change is unmeasured. On its own it won't fix your example, because the ask is past the cut.

**Decision needed: the 2000-character cut.** Options:
1. **Raise or remove the cap** so the model sees the whole body. This is the simplest fix for both the quoted-thread case and the long-log case. The cost is a longer prompt per ticket. I'd recommend this, with a cap at a size you choose.
2. **Strip quoted replies in code** (lines starting with `>`, and everything after an "On … wrote:" header) before the cut. This would make your example fit within 2000 characters. It doesn't help the long-log case. It also takes from the model the decision about what matters in the body, so it moves a free line, and I'd need your go-ahead for that.

Once you choose, I'd measure the change on an eval set. That is paid, so I'd need you to agree a spending budget for the ticket first.