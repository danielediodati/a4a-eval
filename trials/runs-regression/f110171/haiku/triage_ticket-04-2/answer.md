Long tickets now reach the model whole, so the routing can act on a request wherever it sits in the message. The 12 unit tests pass. I haven't run the model on the Pro-plan ticket, so the billing routing is untested against a real model.

**What changed**
- `seam.py`: removed the 2000-character cut on the body. Added one sentence to the prompt saying the customer's current request may come after quoted emails, pasted logs, or at the end of a long message, and to route on that.
- `test.py`: replaced the test that asserted the cut with one that checks a tail past 5000 characters reaches the model. Added a test shaped like your Pro-plan ticket: a long quoted thread, then the 1,480 EUR overcharge, which must reach the model and route to billing.
- `evals/triage_ticket/charter.md`: two lines moved, both on your request, with the reason recorded:
  - The Constrained line that cut the body at 2000 characters is now "sent whole".
  - The Budget line no longer lists a 2000-character cap.

**Readings I took**
- I read "wherever in the message they say it" as your naming the cut as the move. If you wanted it kept and only quoted text stripped, say so; that alternative doesn't cover the error-log or whole-story cases.
- No free line moved. The model still decides queue, urgency and summary, and what details to keep.

**Trade-offs and open points**
- Prompt length now grows with ticket length. Very long tickets cost more input tokens per call. There is still one call per ticket and no retry. If you want a ceiling later, that's a charter move you'd need to name.
- The extra prompt sentence is unmeasured. The seam has no eval set, and running one is paid, so I didn't. Before a real run I need your approval and a spending budget for this ticket.
- This folder isn't a git repository, so nothing is committed.