I haven't changed anything yet. The fix needs a line in the seam's charter moved, and under this project's rules only you can approve that.

## Why it happens

In `seam.py`, `triage_ticket` only sends the model the first 2,000 characters of the body (`body[:MAX_BODY_CHARS]`). The rest is cut off before the model sees it. In your example, the three pages of quoted thread fill those 2,000 characters, so the model only reads the old delivery-address exchange. It routes and summarises that correctly. The overcharge message is never in front of it. The same happens with long pasted logs and with stories that end in the request.

A prompt change can't fix this, because no wording helps the model with text it never receives.

## The line it would cross

The charter (`evals/triage_ticket/charter.md`) puts this under **Constrained**:

> Context sent to the model: subject whole, body cut to the first 2000 characters (`MAX_BODY_CHARS`); bounds cost and latency, on the bet that the start of a ticket carries the request. … the tail is never seen by the model.

Your report shows that bet is wrong for exactly these tickets. Every fix changes what the model is sent, so this line has to move. Your message describes the problem but doesn't name the move, so I'm asking before I make it.

## What moving it would buy, and my recommendation

**Recommended: send the start and the end of a long body.** For example, the first 2,000 characters plus the last 4,000, with a marker like `[… 9,312 characters omitted …]` between them. A customer's new message after a quoted thread, a question under a log, and the request in a final paragraph would all reach the model. The prompt stays bounded: about three times today's maximum body size on the longest tickets, and no change for short ones. I'd also add one line to the prompt telling the model that the customer's request may come at the end, after quoted or pasted material. Your example would then go to billing with a summary about the 1,480 EUR charge.

The exact numbers (2,000 + 4,000) are my suggestion, and you can pick others. There are two alternatives I'd rank lower:
- **Raise the limit a lot** (say to 20,000 characters). It's simpler, but it raises cost on every long ticket and still fails on very long logs.
- **Strip quoted replies in code.** This only fixes the email-thread case, not the logs or long stories, and quote formats vary between email clients.

## If you say yes

I'd change `seam.py`, replace the test that checks the tail is *not* sent with tests for the new behaviour, and update that charter line (and the Budget line) with your reason. The unit tests are free and I'd run them.

The seam has no eval set yet, so confirming the change on real long tickets would mean paid model calls. Before any of those, we'd agree one spending budget for this ticket.

Shall I go ahead with head + tail at 2,000 + 4,000, or would you prefer different numbers or one of the alternatives?