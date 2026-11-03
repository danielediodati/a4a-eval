Long tickets are now read in full, so a request near the end reaches the model. The unit tests pass (12, including a new one built from your overcharge example). I have not checked that the example ticket lands in billing, because that needs a real model call, and I haven't made one without your approval.

**What changed**

- `seam.py`: removed the 2000-character cut on the body, and added one sentence to the prompt: the customer's request may come after long quoted or pasted text, so route and summarise on what they ask for, wherever it sits.
- `test.py`: replaced the test that asserted the tail was dropped with one that checks the whole body is sent. Added a test with 120 quoted lines followed by the overcharge request, checking that the request reaches the model and the ticket goes to billing.
- `evals/triage_ticket/charter.md`: two lines moved, both from the Budget and Constrained sections. The body-length line went from "cut to the first 2000 characters" to "sent in full", and the Budget line now says there is no length cap. The reason recorded is your "wherever in the message they say it".

No new seam was created, so no new charter was needed. The repo is not a git repo, so I did not commit anything.

**Things to decide**

- **Cost.** Prompt size and cost now grow with ticket length, and there is no cap. If you want one, I'd set it high (for example 20,000 characters) and accept that a request beyond it would still be missed. Say the number and I'll add it and amend the charter line.
- **The prompt sentence is unmeasured.** There is no eval set under `evals/triage_ticket`, so there was nothing to run under the EDD process. Checking that the sentence helps, and that the example ticket reaches billing, needs a paid run. I haven't made one. If you approve a budget, I'll start with a free dry run of the cases, then a small paid check of the example.