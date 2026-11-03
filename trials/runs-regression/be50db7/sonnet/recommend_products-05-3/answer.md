I changed the prompt so the model is told the limit, but I haven't confirmed it fixes the cut-off reasons. That check needs a paid model call, which I won't run without your approval.

**Cause.** The prompt only asked for "one short reason". The model had no idea the strip holds 80 characters. The code then cut anything longer at exactly 80, even mid-word. Your two examples are that cut.

**Change.** In `seam.py`, the prompt now says the reason must be a complete thought that fits in 80 characters, and to drop a detail rather than run long. The number comes from `MAX_REASON_CHARS`, so the prompt and the cut can't drift apart. I added a test in `test.py` that the limit reaches the prompt. The 14 unit tests pass.

**Lines I left alone.** The charter says the model writes the wording of each reason, and that code applies a hard 80-character cut with no ellipsis and no re-ask. I kept both. The prompt now gives the model the limit as information, and the wording is still its call. That means I changed no charter line.

**What this doesn't guarantee.** If the model still runs over 80, the code still cuts it mid-sentence. Making that impossible would mean moving a charter line, for example:
- adding a retry or re-ask when a reason runs over;
- cutting at a word boundary or adding an ellipsis;
- dropping the reason when it runs over.

I haven't made any of these. Tell me if you want one, and I'll amend that charter line with your reason.

**Next step.** I'd like to run a small check on real queries, such as your "headphones for travel", and count how many reasons come back whole. There's no eval set in the repo yet, so I'd build a few cases. Nothing paid has run. If you want it, let's agree a spending budget for this ticket first.