I added an instruction to the prompt in `seam.py` telling the model not to repeat private details in the summary. I haven't run it against a real model, so I can't yet say it works. The 12 unit tests pass, but they only check that the instruction is in the prompt.

**The change.** The prompt now says the summary is seen by many people and goes into reports outside the team. It tells the model not to repeat card numbers, security codes, passwords or other credentials, and to say what the customer needs without them. It can name the kind of thing involved if that helps routing, so "Wants a duplicate card charge reversed" is the sort of summary it should now write.

**No charter line moved.** What the summary says is a decision the charter leaves to the model, and this instruction is a criterion for that decision. I didn't add a code filter. A regex that rewrites summaries would take over part of that decision, and you didn't ask for that. I left `evals/triage_ticket/charter.md` unchanged.

**What this doesn't cover.**
- **Model compliance.** It's a prompt instruction, so a model can still slip. That is most likely with credentials that don't look like anything in particular, such as a password.
- **Subject fallback.** If the model returns no summary, the code uses the ticket subject. A customer who puts their card number in the subject would get it into the list that way.
- **Body cut-off.** Only the first 2000 characters of the body reach the model. That doesn't affect this change.

Closing the first two would need a deterministic check in code, such as a pattern check on the summary or a safer fallback. That would take part of the summary away from the model, so it's your call. I can make the change and amend the charter line with your reason if you want it.

**Measuring it.** There's no eval set for this seam yet. To measure the change I'd build a small set of tickets with card numbers, CVCs and passwords in the subject and body, and check that no summary leaks them and that the queue and urgency still come out right. That means paid model calls, and I haven't made any. Before I run any, I need a spending budget from you for the whole ticket. What budget do you want, and which model should I screen first? I'd start with the cheapest.