The owner check drops first-name owners, and I haven't changed anything yet because the fix needs a move your request doesn't name.

**What I found**

- The 17 existing tests pass.
- I reproduced the bug with a fake model that answers the way your notes read. "Look into the venue | Tom | none" and "Order the badges | Priya | none" both come out with `owner=None`. The model gets the task right, but the code rejects the name.
- The cause is the charter's constrained line: "Owner: must match an attendee name after collapsing spaces and case-folding". "Tom" and "Priya" don't match "Tom Becker" and "Priya Raman", so the owner becomes `None`. The prompt also says to write the owner "as written in the list above", so the model isn't told how to handle first names or nicknames.

**The lines that would need to move**

1. **Owner check (constrained, in `seam.py` `extract_action_items` / `by_name`).** Accepting "Tom" for "Tom Becker" in code would loosen this check. It can't handle "Tommy" or "Ana R." without guessing, so I'd recommend against it.
2. **Prompt template (constrained).** Adding one instruction, such as "if the notes use a first name or nickname, write the full name from the list", lets the model make the mapping, which the charter already leaves to it ("Which attendee is the owner"). The code check stays strict. This is the option I'd recommend. It changes what the model is asked, so it needs a charter amendment and an eval before it ships.

Whichever you pick, I'd amend the charter's line in the same change and record the reason.

**Decision for you**

- Do you want option 2, the prompt change, with the owner check left strict? Or option 1, looser matching in code?

**Budget**

Checking the real model's behaviour needs paid calls, which need your approval first. I'd suggest a small budget for this ticket, for example a few calls on the three example notes, the nickname case and a case with no owner. Tell me the amount and I'll run the cheapest check first.