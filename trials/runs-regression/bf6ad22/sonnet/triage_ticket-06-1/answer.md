I added an instruction to the prompt telling the model to leave private details out of the summary. I haven't checked that it works on real tickets. The 12 unit tests pass, but they only confirm the instruction is in the prompt. No model has run, and nothing paid was spent.

**What changed** (`seam.py`, one new test in `test.py`): the prompt now says the summary appears in a widely seen list and in reports sent outside the team. It tells the model not to include card numbers, security codes, passwords, or account or ID numbers, and to say what the customer needs instead. It uses your card example as the model's guide: "wants a duplicate card charge reversed".

**Charter:** no line moved, so the charter is unchanged. The summary's wording is a decision the charter leaves to the model. A criterion the model applies by reading each ticket informs that judgement and doesn't take it over. The git base check wasn't possible because this folder isn't a git repository, so I compared against the charter as it stands.

**Not measured.** The seam has no eval set, so I can't tell you how often the model still leaks a detail. If you want that measured, ask for an eval set (the `eval` skill writes it). I'd include tickets with card numbers, passwords and similar details. Before any paid run we'd agree one spending budget for the whole ticket.

**Two gaps remain, and closing either one moves a charter line:**
1. **The model can still slip.** A prompt instruction isn't a guarantee. The only hard guarantee is a code check that strips or blocks card-like numbers in the summary. That would make the summary's content constrained, where the charter now says code never checks it. I haven't done this because you didn't ask for it.
2. **The subject fallback can leak.** When the model returns no summary, code uses the ticket subject. If a customer puts a card number in the subject, it goes into the list unfiltered. The model never sees that path, so the prompt change doesn't cover it.

Do you want me to add the code safeguard for either gap? If so, I'll amend the charter line with your reason.