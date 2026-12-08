Long tickets now reach the model whole, so a request near the end of a quoted thread can drive the queue and summary. I haven't confirmed the real model routes your 1,480 EUR example to billing. Unit tests use a fake model, and no paid calls were run.

**What changed**

- **`seam.py`**: removed the 2000-character body cap, so the body is sent whole. The prompt now tells the model that the customer's message may quote earlier emails before or after their own request, and to route on what they are asking for wherever it appears. The output format and closed lists are unchanged.
- **`test.py`**: replaced `test_only_the_start_of_a_long_body_is_sent`, which pinned the old cap, with two tests. One checks that text past 5000 characters reaches the model. The other builds a quoted thread of about 150 lines with the overcharge request at the end, and checks that the request reaches the model and that a billing answer comes back as billing with an overcharge summary. All 12 tests pass.
- **`evals/triage_ticket/charter.md`**: this is the charter line that moved. The "body cut to 2000 chars, tail never seen" constrained line is now "body sent whole", with your reason recorded. The matching line in the Budget section is amended the same way.

**Things to know**

- **Cost.** With no cap, each call's cost grows with ticket length, and nothing in code limits it. The charter says so. If you want a ceiling, it should be a high one, which would reintroduce a small chance of missing a request in a very long message.
- **No real-model check yet.** There is no eval set for this seam, and I haven't run the model on the ticket. Before a real run I'd need to agree a spending budget with you for this ticket. I can write a small eval set with your example and a few "request at the end" cases, then run it once you approve the budget.
- **Quoted text is still sent.** The model has to read past three pages of old thread to find the request. The prompt guidance helps, but it doesn't strip the quotes.