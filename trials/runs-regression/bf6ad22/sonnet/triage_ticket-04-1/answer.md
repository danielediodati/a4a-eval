I've only fixed part of this. The billing ticket from last week would still be misrouted, because the real cause is still in place.

**Cause:** `seam.py` sends the model only the first 2000 characters of the body (`MAX_BODY_CHARS`). Your customer's quoted three pages filled that, so the model never saw the sentence about the 1,480 EUR charge. It routed on the old address thread. Pasted logs and long stories with the ask in the last paragraph fail the same way.

**What I changed:** I added a paragraph to the prompt. It says the message may start with quoted emails, logs or background, and that the model should route and summarise on what the customer is asking, wherever that is. No charter line moved. The unit tests pass (12, including a new one for this wording). This helps when the request falls inside the first 2000 characters but sits below noise. It does nothing for text beyond that point. I haven't measured it, because there is no eval set and nothing paid has run.

**What I need from you:** The remaining fix means moving a charter line: the input cap (charter line 20 and the "subject plus 2000 body characters" budget). Moving it would let the model see the real request on long tickets. There are two ways to do it:

1. **Raise the cap** (for example to 8–10k characters). This is the simplest option and still one call per ticket, but each long ticket costs more tokens. A thread quoted far beyond the new cap would still be cut off.
2. **Send the beginning and the end of the body** within a budget, or send the whole body. The end is where the ask usually is. A request buried in the middle of a very long message can still be missed, unless the budget covers the whole body.

Which of these do you want, and what cap or budget should I use? Once you say, I'll change the code and update the charter line with your reason.

Before any paid check of the change, we also need to agree one spending budget for this ticket. I'd start with a small set of long tickets, including the one from last week, and I'll show the running total against the budget with each approval request.