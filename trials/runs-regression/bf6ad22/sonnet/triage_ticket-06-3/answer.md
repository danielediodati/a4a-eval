I changed the prompt so the model is told to leave card numbers, security codes, passwords and similar secrets out of the summary. I haven't tested whether the model actually follows that. The 12 unit tests pass, but they only check that the instruction reaches the model, and I made no model calls.

**The change** (`seam.py`): the prompt now says the summary is shown in a widely seen list and copied into reports. It tells the model to say what the customer needs without private details that only the handling agent should see, and to describe them generally instead. Its examples are "a duplicate card charge" and "sign-in problem". The prompt's examples are the only wording it dictates. I added one test to `test.py`.

**Charter:** the charter lists the summary's content and phrasing as free, so no line moved. The new text is a criterion the model applies by reading each ticket, not a fixed reply or a menu. I left the charter unchanged. It still says the prompt asks "only" for one sentence saying what the customer needs, which is now slightly out of date. Updating it would be a change to the charter that you haven't asked for.

**Not measured:** the seam has no eval set. If you want one, including cases like your two examples, ask for it and the `eval` skill will write it. No paid calls were made, so no spending budget was needed.

**What this doesn't guarantee:** a model can still repeat a secret now and then, and nothing in code catches it. A code check on the summary, such as stripping card-number or password patterns, would catch those. It would also take the content of the summary away from the model, which the charter leaves free. That is your call. I held back because the prompt change meets the request.

**Not covered:**
- **Subject fallback:** if the model gives no summary, the code falls back to the ticket subject, which could also contain a secret.
- **Text in `body` and `subject`:** both go to the model unredacted. That's needed so it can route the ticket, and agents still see them inside the ticket.