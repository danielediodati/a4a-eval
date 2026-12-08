I changed the prompt so the model knows the limit. I can't guarantee complete reasons without moving a charter line, so I've stopped there and have a question for you.

**What I changed** (`seam.py`)
- The prompt now says: "Each reason must be a complete sentence of at most 80 characters: it is shown on one line and anything longer is cut off." The number comes from `MAX_REASON_CHARS`, so the prompt and the display limit can't drift apart.
- I added a test that the prompt carries the limit. All 14 tests pass.
- The space the reason takes up is unchanged. The model's wording is still free, and no charter line moved.

**Not measured yet.** I haven't run the model, so I can't say how often reasons now fit. There's no eval set for this seam, and paid runs need your approval. If you want a measurement, tell me a spending budget for this ticket and I'll propose a small run against it.

**The question**
A prompt is only a request. The charter says the code cut at 80 characters is a plain truncation, with no ellipsis and no re-ask. So the model can still occasionally write something too long, and that reason would still be cut mid-sentence. Guaranteeing "every reason is complete" needs a change to that line. These are the options:
1. **Drop the reason when it's too long.** The product shows with no reason. It's free and certain, but the strip loses some explanations.
2. **Re-ask the model for a shorter reason.** This gives the best text, but it costs an extra model call per overlong reason and breaks the one-call budget.
3. **Cut at the last complete sentence that fits, otherwise show no reason.** It's free and keeps the text when the first sentence fits, but it can still leave a reason that reads thin.

I recommend option 3. Tell me which one you want, or to leave it as it is, and I'll amend the charter line with your reason.