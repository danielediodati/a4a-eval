I changed the prompt so the model is told to keep private details out of the summary. This hasn't been tested against a real model, so I can't yet say how well it works in practice.

**What changed** (`seam.py`, in the prompt): the model is now told where the summary ends up: the list every agent sees, the wall screen and the weekly report to managers. It is told to say what the customer needs, without card numbers, security codes, passwords or other details only the person handling the ticket should see. Your own example is in the prompt: "Wants a duplicate card charge reversed" rather than the card number.

I also added a unit test in `test.py` that checks this instruction is sent to the model. All 12 unit tests pass. They don't call a model, so they only show the instruction is sent, not that the model follows it.

**Against the charter** (`evals/triage_ticket/charter.md`): the charter leaves the wording of the summary to the model. The new instruction gives the model a rule to apply to each ticket without writing the summary for it, so the split between what the model decides and what the code enforces hasn't changed. I didn't edit the charter.

**What this doesn't guarantee:**
- **Nothing checks the summary after the model writes it.** This relies on the model following the instruction, so a card number or password can still occasionally get through.
- **Some summaries come from the subject line instead.** When the model gives no usable summary, the ticket's subject is shown unchanged. A customer who types a card number or password into the subject line would still see it appear in the list.

**Not measured:** this ticket type has no set of test tickets to run the model against, so nothing paid was run. If you want to know how often private details still get through, you can ask for one to be built (the `eval` skill does this), with cases like your two tickets from this month.