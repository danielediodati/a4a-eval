Long tickets now reach the model in full, so a request near the end of a message can route the ticket. The unit tests pass (12 of 12), but I have not checked the real model on your 1,480 EUR example, because that needs a paid call.

**What changed**
- `seam.py`: removed the 2000-character body cut, so the whole body is sent. I added one sentence to the prompt: the customer's request can be anywhere in the ticket, including after quoted emails or logs, so route on what they are asking for.
- `test.py`: replaced the test that pinned the cut with two tests. One checks that the tail of a 5000-character body reaches the model. The other checks that a request after a long quoted thread reaches the model and that a billing answer lands in `billing`.
- `evals/triage_ticket/charter.md`: moved one line, the body cap. It is now "body sent in full", with your reason written in. I also updated the matching budget line, so the body cap is no longer listed there.

**Charter line moved:** the body cap, from constrained to unlimited. You named this move with "wherever in the message they say it", which the cap prevents.

**Trade-offs to decide on**
- Input size per call now grows with the body length. I did not add a ceiling. A very large pasted log will be sent whole, and I can add a high ceiling if you want one.
- This is not a new seam: the model call and its output are the same as before. No new charter was needed.

**Not done**
- I made no paid model calls. The triage eval set does not exist yet, so the billing example is not checked against the live model. Checking it needs an eval run, and I would agree a spending budget with you before the first paid call.
- The project is not a git repository, so I did not commit anything.