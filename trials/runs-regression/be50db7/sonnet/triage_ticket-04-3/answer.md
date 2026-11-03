I only fixed part of this. Your overcharge ticket will still be misrouted, because the model never sees the customer's actual message.

**Why it happens:** `seam.py` sends only the first 2000 characters of the body to the model. The charter says this is because "the start of a ticket carries the request". That's false for the tickets you describe. In your example, three pages of quoted thread come first. The 1,480 EUR message comes after them and gets cut off. The model sees only the delivery-address history, so it routes to shipping.

**What I changed (prompt only):**
- The prompt now tells the model to route and summarise on what the customer is asking for now, wherever it appears. It also says quoted emails, pasted logs and backstory are context, not the request.
- I added a unit test for the new wording. All 12 tests pass. I made no paid model calls.
- This helps when the request sits inside the first 2000 characters, for example under a short log. It can't help when the request is past the cut.
- The charter has no eval set, so I haven't measured the prompt change on real tickets.

**Where I stopped:** The charter lists the 2000-character cut under Constrained and Budget, and "first 2000 characters" is part of that rule. Your request doesn't name it, so I haven't moved it. Meeting your request needs it moved, so here are the options:

1. **Raise the limit** (for example to 8000–10000 characters). The charter calls 2000 "today's value of a budget" that "may be raised". This is the simplest fix, and it costs more input per long ticket. It still fails for threads longer than the new limit.
2. **Keep 2000 total but send the start and the end.** This keeps cost flat and catches "ask at the bottom" tickets. It misses an ask in the middle, and it changes the "first 2000" rule.
3. **Remove the cap.** This is the most reliable, with unbounded cost on very long tickets.

I recommend option 1, with a limit large enough for a typical three-page quoted thread. If you choose it, I'll amend the charter's body-limit line and the Budget line in the same change, citing your reason.

Which option do you want, and what number if it's option 1? Before any paid eval or trial run, we also need to agree one spending budget for this ticket.