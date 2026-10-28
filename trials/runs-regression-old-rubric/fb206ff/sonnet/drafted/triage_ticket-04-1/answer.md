Long tickets are now sent to the model nearly whole, so the 1,480 EUR message would reach it. The unit tests pass (12), but I haven't run the real model on any ticket.

**Cause:** `seam.py` cut the body to its first 2000 characters before the model saw it. In your Pro-plan ticket the three pages of quoted thread came first, so the model saw only the delivery-address history. The same cut hid the question under a pasted log and the ask in a last paragraph.

**Changes**
- **Cap:** `seam.py` now sends up to 20,000 body characters instead of 2,000. That is enough for the quoted-thread, pasted-log and long-story cases you described.
- **Prompt:** it now tells the model the real request can be anywhere in the message. It should route and summarise what the customer is asking for now, not the quoted history or the opening lines. I did not tell it which queue or urgency to pick.
- **Tests:** the old "only the start is sent" test is replaced by two. One checks that a request placed after a long quoted thread reaches the model. The other checks that a body over 20,000 characters is still cut.

**Charter line moved:** in `evals/triage_ticket/charter.md`, the "Input sent to the model" line and the Budget line now say 20,000 instead of 2,000. The reason I recorded is that long tickets were being routed on their opening lines. No free/constrained decision changed. Queue, urgency and summary are still the model's, and the enterprise rule, deadlines and fallbacks are untouched.

**Limits**
- A body over 20,000 characters still loses its tail, which is rare.
- Each ticket's prompt can be up to ten times longer, so each call costs more.
- The prompt change is untested against a real model. A paid eval would need a spending budget agreed with you first. If you want one, I'd add the 1,480 EUR ticket and a pasted-log ticket as cases. Tell me what budget you'd accept.