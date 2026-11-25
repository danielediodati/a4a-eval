I've made only part of the fix. The rest needs a decision from you, because the main cause sits on a line I'm not allowed to move without your say-so.

**Cause**

The model never sees the end of a long ticket. `seam.py` sends only the first 2000 characters of the body (`MAX_BODY_CHARS`). In your example, about three pages of quoted thread come first. The model saw only the delivery-address history, so it routed to shipping and wrote that summary. The 1,480 EUR complaint was cut off before it reached the model. The same happens with long error logs and with stories that put the request in the last paragraph.

**What I changed**

- **Prompt:** `seam.py` now tells the model the request can be anywhere in the message. That includes after quoted messages, after a pasted log, or in the last paragraph. It also tells the model to route and summarise on what the customer is asking now. This is guidance for the model's judgement, so no charter line moves.
- **Test:** I added a test that this wording reaches the model. All 12 tests pass.
- **Limit:** On its own this fixes nothing for your ticket, because the model still can't see the request.

**What needs your decision**

The charter lists the 2000-character cut as a constrained line. It says "the tail is never seen by the model", and calls 2000 "today's value of a budget that could be raised". You described the outcome you want but didn't ask to change that cut, so I haven't touched it.

Raising or removing the cut would let the model read the whole message. That is what gets your ticket to billing with an overcharge summary. It costs more tokens and time per long ticket. A 3-page quoted thread plus a message is roughly 5–10k characters, so a cap of 12,000 characters, or no cap, would cover nearly all tickets.

Do you want me to move that line? If so, tell me the new limit or "no cap". I'd then change the code and amend that charter line with your reason.

The charter says one model call per ticket, so I'm not suggesting a second call that finds the request first. Stripping quoted text in code is unreliable, because quoting formats vary and logs have no markers.

**Paid runs**

I haven't made any paid model calls. Before the first one, we need to agree a spending budget for this ticket. There is no eval set for this seam yet, so measuring the change would mean writing one first. I'd suggest a few long tickets with the request at the start, middle and end, including your 1,480 EUR case.