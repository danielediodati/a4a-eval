I added an instruction to the summary prompt telling the model not to repeat private details. It is not measured, and it only lowers the chance that a card number or password reaches the list. The 12 unit tests pass.

**What changed**
- **Prompt:** `seam.py` now says the summary is seen by many people and copied into reports. It tells the model to leave out card numbers, security codes, passwords, account or ID numbers and addresses, and to name the kind of thing instead. Your example becomes "a duplicate card charge", not the number.
- **Test:** `test.py` has a new check that the instruction is in the prompt.

**Charter**
- **Moved lines:** none. The charter leaves the summary's wording to the model, and this adds a criterion the model applies by reading each ticket. It doesn't dictate the answer.
- **Charter file:** I left it as it was.

**Not measured**
- **No eval set:** `triage_ticket` has no eval set, so I ran no paid calls and have no leak rate. I wrote no eval set, since you didn't ask for one.
- **What the unit test shows:** it only shows the instruction reaches the model. It doesn't show the model obeys it.

**What this doesn't cover**
- **Model slips:** a model can still slip, and nothing in code catches it.
- **Subject fallback:** if the model's answer is unusable, the summary falls back to the ticket subject, which the customer may also have filled with a card number.

Closing either gap means a code-side redaction of the summary, or the model never writing it. That would take a decision the charter gives the model, and I haven't done it. If you want it, say so and I'll amend the summary line in the charter with your reason. The cost is that a pattern filter misses things like a password with no obvious shape.

If you'd like a measured result, say so and I'll build a small eval set of oversharing tickets. That is paid, so we'd agree a budget before any call.