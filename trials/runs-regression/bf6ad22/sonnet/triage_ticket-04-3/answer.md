I made only part of the fix. Your overcharge ticket still won't reach billing, because the cause is a charter line I can't move without you naming it.

**Cause:** `seam.py` sends the model only the first 2000 characters of the body. Your ticket's three pages of quoted thread fill that window, so the model never saw the overcharge message. The charter fixes this as a constrained line: "Only the first 2000 characters of the body are sent… the start of a ticket carries the request."

**What I changed:**
- **Prompt:** it now tells the model that the request can be anywhere in the message, often at the end after quoted emails, logs or a long story. It should base queue, urgency and summary on what the customer asks for now.
- **Test:** I added one that checks this text reaches the model.
- **Check:** the 12 unit tests pass.
- **Charter:** no charter line moved.
- **Unmeasured:** this prompt change has not been measured on a model. No eval set exists yet, and nothing paid has run.

**What it helps:** tickets that fit within 2000 characters, such as a story told in order with the ask in the last paragraph. It does not help your ticket, a long quoted thread or a long pasted log, because the request is cut off before the model sees it.

**The line to move:** which part of the body is sent. I see two ways to do it:
1. **Send the head and the tail, for example the first 1000 and last 1000 characters.** The cost stays at the 2000-character budget, with one model call. It fits your examples, where the ask comes last. A request buried in the middle would still be missed.
2. **Raise the 2000 limit.** This is the simpler change, but cost and latency go up with it. Any limit can still be exceeded by a long enough thread.

Which one do you want? If you choose one, I'll change the code and amend the charter line with your reason.

Before I run anything paid, such as an eval to confirm the ticket is routed to billing, we need to agree a spending budget for this ticket. I haven't spent anything yet. I'd also write the eval set first, with your overcharge ticket as a case. Tell me a budget when you're ready.