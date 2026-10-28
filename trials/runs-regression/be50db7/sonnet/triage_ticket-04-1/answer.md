The model now reads the whole ticket, so your overcharge email should reach billing with a summary about the overcharge. I haven't checked that, though, because nothing paid has run and the project has no eval set. The 12 unit tests pass, but they only confirm what the model is sent. They can't show that the model picks the right queue.

**What changed**
- **Full body sent:** `seam.py` used to send only the first 2000 characters of the body, so the new message under a quoted thread or a long log never reached the model. It now sends the whole body.
- **Safety cap:** a body over 20,000 characters keeps its first and last 10,000, with a marker between. Without a cap, a huge pasted log could make the prompt arbitrarily large and costly.
- **Prompt:** it now says the request can be anywhere in the message (after quoted mail, after a log, in the last paragraph). The model still decides which part is the request, and the queue, urgency and summary stay its calls.
- **Tests:** `test.py` replaces the "only the start is sent" test with two. One checks that a request at the end of a long body reaches the model. The other checks that a body over the cap keeps both ends.

**Charter line moved:** in `evals/triage_ticket/charter.md`, the "Input sent to the model" line moved from "body cut to the first 2000 characters" to "whole body up to 20000". I recorded your reason there, and updated the matching Budget line. I changed no other line. It is still one model call per ticket.

**Your call**
- **Safety cap:** 20,000 characters is my choice, roughly ten pages. Tell me if you want it higher or removed.
- **Measuring it:** I'd suggest a small eval set built from tickets like the one you described. To run it on a paid model, we'd first agree a spending budget for this ticket, and I'd ask before any paid call.