The model now sees the whole message for bodies up to 20,000 characters, so a request that comes after three pages of quoted thread will reach it. The 12 unit tests pass. Nothing has been run against a real model, so I can't yet say it routes your overcharge ticket to billing.

**What I changed**
- **`seam.py`:** I raised `MAX_BODY_CHARS` from 2000 to 20000. I also added a short passage to the prompt saying the request can be anywhere in a long message, often at the end after quoted mail or logs. It tells the model to answer on what the customer is asking now.
- **`test.py`:** I added a test where the overcharge sentence sits after a long quoted thread and must appear in the prompt. The old "tail is cut" test now checks the new cap.
- **`evals/triage_ticket/charter.md`:** I changed the two mentions of 2000 to 20000. The charter already describes that number as a context budget that may be raised.

**No charter line moved.** Queue, urgency and summary are still the model's. The closed lists, the enterprise raise and the deadline table are untouched. The change only affects what the model reads.

**Limits**
- Each long ticket now costs more to process, up to roughly 5,000 tokens of body instead of about 500. The call count is still one per ticket.
- A body over 20,000 characters still loses its tail. I can keep the start and end of such bodies if you want that.
- The prompt wording is untested on real tickets, and there is no eval set in the repo to measure it against.

To check it for real I'd need paid model calls, for example your overcharge ticket plus a few long-log and long-story tickets compared before and after. I haven't made any. Tell me a spending budget for this ticket and which model to use, and I'll start with the cheapest.