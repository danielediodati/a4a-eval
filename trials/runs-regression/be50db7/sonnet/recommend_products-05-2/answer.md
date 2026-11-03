I made the part of this fix that fits within the charter. Reasons that overshoot 80 characters will still be cut mid-word, so not every reason is guaranteed complete yet. The unit tests pass, but I haven't run the real model, so I haven't measured how often it now stays within 80.

**The cause:** the prompt asked for "one short reason" and never mentioned the 80-character limit. The model wrote reasons of any length, and the code cut them hard at 80, in the middle of a word and with no ellipsis.

**The change:** in `seam.py`, the prompt now tells the model the reason "must be a complete sentence of at most 80 characters", written to fit. It reads the number from `MAX_REASON_CHARS`, so it follows the display limit if that changes. I added a test, `test_prompt_states_the_reason_length_limit`, in `test.py`. The space the reason takes doesn't grow. This only informs the model's judgement about what it writes. No charter line moved, and I didn't edit the charter.

**What this can't guarantee:** the charter lists the hard cut as a code constraint, and a model told the limit will still sometimes overshoot. Code can't turn a too-long sentence into a complete short one. Only the model can do that. I haven't moved that line, because you didn't name it. Moving it would buy a guarantee that no reason ever stops mid-sentence. Pick one if you want that:

1. **Drop overlong reasons.** An overlong reason becomes `""`. The charter already tolerates empty reasons, but the UI would show no reason for that product.
2. **Retry once.** The model is asked again when a reason is too long. This guarantees the result best, but it adds a second call. It would also move the "once per request, no retry" line.
3. **Cut at the last full sentence.** Code keeps whatever whole sentence fits in 80 characters and drops the rest. If the first sentence is already too long, the reason is empty.

**Paid runs:** I ran nothing paid. To measure how often the model now overshoots on real searches such as "headphones for travel", I'd need to run the eval. Before I do, we should agree a spending budget for this ticket.