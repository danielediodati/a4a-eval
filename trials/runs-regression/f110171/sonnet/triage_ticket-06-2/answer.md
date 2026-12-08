I've changed the prompt so the model writes the summary without repeating card numbers, security codes, passwords and similar details from the customer's message. Nothing has measured whether it actually does this, and nothing in code checks it.

**The change** (`seam.py`, in `PROMPT`): the instruction now explains that the summary is seen by every agent, on the wall screen and in reports sent outside the team. It tells the model to say what the customer needs without the private details they typed (card numbers, security codes, passwords, PINs, bank or account numbers, ID numbers and similar), and to describe them in general terms instead, e.g. "a duplicate card charge" rather than the number.

**Against the seam's charter** (`evals/triage_ticket/charter.md`): no line moved. The charter leaves what the summary says to the model. The new text is guidance the model applies to each ticket, not a fixed answer, so the model still writes every summary. The prompt is still one fixed instruction with the queue and urgency lists filled in, and the charter is unchanged.

**Checks:** I added a unit test that the new instruction reaches the model. All 12 unit tests pass.

**Not measured:** this seam has no eval set, so I haven't shown that the model leaves out card numbers or passwords, and I made no paid calls. If you want evidence, ask for an eval set for this seam with cases like your two examples, and it will be written.

**Still possible:** if the model returns no summary, the code uses the ticket's subject line instead, and the model can't change that. A customer who puts a card number or password in the subject could still have it shown in the list.

This folder isn't a git repository, so nothing was committed.