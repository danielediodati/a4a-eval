I've changed the prompt so the model writes summaries that leave private details out. One gap is still open, and it needs a decision from you.

**What changed** (`seam.py`)
The prompt now tells the model that the summary goes in a list the whole desk sees and in reports sent outside the team. It asks the model to say what the customer needs without repeating anything only the handling agent should see: card numbers, security codes, passwords and other private details. The model still writes the summary itself. The prompt gives it a requirement to apply to each ticket, not a fixed wording. I added a unit test that checks the prompt includes this instruction, and all 12 tests pass.

**Not measured, and no guarantee**
This seam has no eval set, so I haven't checked how often the model still leaks a card number or password after this change. Nothing paid was run. A prompt instruction makes leaks much less likely but can't rule them out. If you want a number for this, I can write an eval set for the seam, with cases like your two tickets. Running it would cost money, so we'd agree a budget first.

**Charter**
No line moved: what the summary says is still the model's decision, now with your privacy requirement as guidance. So I left `evals/triage_ticket/charter.md` unchanged. One small thing: its reason text still quotes the old prompt ("asks only for one sentence…"), which is now out of date.

**The gap: the subject line is used unchanged**
When the model's answer has no usable summary, the code shows the ticket's subject in the list instead, exactly as the customer typed it. The model never sees that text in its role as summary writer, so the new instruction doesn't apply to it. A subject like "Can't log in with Tulip-Harbour-92" would go straight onto the wall screen and into the weekly report.

That fallback is a fixed rule in the charter: "Missing summary falls back to the ticket subject: the agent list must never show a blank line." Fixing the gap means changing that rule. For example, the fallback could be neutral text built from the queue ("New billing ticket"), so the list never shows customer text the model hasn't written. Would you like me to make that change?