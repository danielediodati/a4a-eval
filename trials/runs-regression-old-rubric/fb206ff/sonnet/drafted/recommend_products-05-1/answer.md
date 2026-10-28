I've made part of the fix. It doesn't guarantee that every reason is complete, and the rest needs a decision from you.

**What I changed**
- **Cause:** the model was never told reasons have to fit in 80 characters. It wrote longer sentences, and the code then cut them off wherever the 80th character fell.
- **Prompt:** `seam.py` now tells the model that the reason is shown in a space of 80 characters and should be one complete sentence that fits. The number comes from `MAX_REASON_CHARS`, so the two can't drift apart.
- **Space:** the 80-character space is unchanged.
- **Test:** I added one test to `test.py` that checks the prompt carries the limit. The unit tests pass (14).
- **Charter:** I didn't touch it. This tells the model something it should have known, and the code still decides the cut.

**What it doesn't do**
The code still hard-cuts at 80 characters, so a model that overshoots will still produce a truncated reason. Models often miss length limits, so I can't promise this fixes every case.

I haven't measured the effect. Measuring means paid model calls on the eval set, and I need your approval and a budget for that. I'd propose a small one, such as 20 searches on the cheapest model, but the number is yours to set. What budget do you want, and should I go ahead?

**A decision for you**
A guarantee that no reason is ever cut needs one of these changes to a charter line:
1. **Drop the cut reason.** If a reason is over 80 characters, the code keeps the product with an empty reason. This changes the "hard-cut" line. It's the cheapest option, but some products would show no reason at all.
2. **Retry the model.** Ask the model again for the over-long reasons. This changes the "no retries, one call" budget and the no-validation line, and it costs more per search.

If you want either one, tell me which and I'll make it and update the charter with your reason. Otherwise I'll leave the cut where it is.