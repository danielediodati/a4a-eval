Long tickets now reach the model in full, so the request can be routed on wherever it appears in the message. The unit tests pass (12 of 12), but I have not run the real model, so I haven't confirmed that the 1,480 EUR ticket lands in billing.

**What changed**
- **`seam.py`**: the body was cut to its first 2000 characters before it reached the model. That cap is removed, and the body is sent whole.
- **`seam.py` prompt**: I added one sentence telling the model that the request can sit after quoted emails, after a pasted log, or at the end of a long story, and to route on what the customer is asking for now. This informs the model's judgement and doesn't change any constrained line.
- **`test.py`**: the old test asserted the tail was never sent. It now checks that a long body's tail reaches the model. A new test sends a 300-line quoted thread followed by the 1,480 EUR question and checks that the question reaches the model.
- **`evals/triage_ticket/charter.md`**: this is a seam move, so I amended two lines. The body line in "Constrained" and the body cap in "Budget" now say there is no cap, with your reason. The 120-character summary cap and the one-call rule are unchanged.

**Seam lines moved:** the 2000-character body cap, moved to no cap, because you asked for the request to be routed wherever it sits in the message.

**Trade-off:** a very long paste now costs more tokens per call. The charter says a cap can come back as a budget decision if that cost matters.

**Not done**
- I did not run the model on the example ticket, or any paid call. Nothing paid runs without your approval, and the directory has no eval set for this seam.
- If you want, I can agree a spending budget for a small run that checks the quoted-thread ticket and a log-plus-question ticket against the real model.
- No new seam was created, so no new charter was needed.
- The folder is not a git repo, so I did not commit.