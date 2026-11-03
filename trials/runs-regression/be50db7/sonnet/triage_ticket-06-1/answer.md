I added an instruction to the prompt telling the model to leave private details out of the summary. I haven't checked whether it works, and it can't guarantee a card number never gets through.

**What changed**
- `seam.py`: the prompt now says the summary is seen widely and copied into reports outside the team. It tells the model to describe card numbers, security codes, passwords and other secrets by kind ("a duplicate card charge", "access to the account") rather than repeat them.
- `test.py`: one new test checks that the instruction reaches the model. All 12 tests pass.

**What is not covered**
- **Not measured:** the seam has no eval set, so I haven't tested whether the model now writes summaries like "Wants a duplicate card charge reversed". I made no paid model calls. If you want that measured, I'd need an eval set with your two examples and similar tickets. We would also agree a spending budget before any paid run.
- **No guarantee:** the charter gives the wording of the summary to the model, and code never checks it. A model can still slip, so an unusual secret could still appear in a summary. A code filter on the summary would catch what the prompt misses, but it would move that line of the charter, so I left it out. If you want it, tell me and I'll add it and amend the charter with your reason.
- **Fallback path:** if the model's answer has no usable summary, the code falls back to the ticket subject. A customer who types a secret into the subject line would still show it in the list. Fixing that would also move a charter line, so I left it.

No charter lines moved and the charter is unchanged. No new seam was created.