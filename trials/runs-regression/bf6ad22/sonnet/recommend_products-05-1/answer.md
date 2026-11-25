I haven't changed anything yet. Fixing this needs a line in the charter moved, and you haven't named that move.

**Why the reasons get cut.** The prompt in `seam.py` asks for "one short reason" and never mentions the 80-character limit. The model writes natural sentences of 90 to 120 characters. Code then hard-cuts them at 80 (`seam.py:56`), which is how "…lasts a whole wor" happens.

**Why code alone can't fix it.** Every code-side option falls short of a complete thought:
- Cutting at a word boundary or adding an ellipsis still leaves a truncated sentence. It also changes the charter's "hard-cut, no ellipsis" line.
- Dropping reasons that are too long leaves the product with no reason.
- Retrying the model is ruled out by the charter ("No retries").

The model has to know the space it's writing for. That means changing the prompt's instruction wording, and the charter fixes the prompt shape: "the instruction wording and answer format".

**Proposed change, if you approve:**
1. Add one sentence to the prompt's instruction. It would say each reason must be a single complete sentence of at most 80 characters, so the model writes to fit. This only informs the model. What it says and in which language stays free.
2. Keep the 80-character hard cut in code as a backstop. The 80 and the space the reason takes up don't change.
3. Amend the charter line "Prompt shape is fixed…" to say the instruction now states the 80-character limit and why: reasons were being cut mid-word.
4. Add a free unit test that the prompt states the limit.

**Cost.** Measuring whether this works needs real model calls, and there's no eval set for this seam yet. Nothing paid runs without your approval and an agreed budget for the whole ticket. Writing the cases and running the free local checks costs nothing.

**Questions for you:**
- Do you approve moving the "prompt shape is fixed" line as described?
- What spending budget should I work to for the eval runs? I'd start with the cheapest model.