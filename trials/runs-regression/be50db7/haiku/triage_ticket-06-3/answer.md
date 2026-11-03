I added a privacy instruction to the summary prompt, but I haven't verified that a real model follows it. The unit tests pass (12 of 12), but they use a fake model.

**What changed**
- `seam.py`: the prompt now tells the model to leave out any card number, security code, bank details, password or other secret, and to write "their card" or "their password" instead. The summary is described as shown to agents and managers, so the model knows why.
- `test.py`: one new test checks that the prompt contains that instruction.

**Charter and lines**
- No line moved. The instruction informs the model's wording, which the charter already lists as free, so `evals/triage_ticket/charter.md` is unchanged.
- No new seam was created.

**Not done**
- No paid calls and no eval run. There's no eval set in the repo, and I didn't want to spend on a model run without your approval. Before you rely on this, run a few real tickets with card numbers and passwords through the model and check the summaries.
- A prompt instruction is not a guarantee. A model can still echo a secret. A code-side check, such as rejecting summaries with a 13+ digit run or a password-looking string, would add a constraint the charter doesn't list. I haven't added one because you didn't ask for it. Say the word if you want it.

**A gap I found and left alone**
- When the model returns no summary, `triage_ticket` uses the raw customer subject as the summary. If a customer put a card number in the subject, it goes straight into the list with no instruction involved. The charter lists "missing summary becomes the subject" as a constrained line, and you didn't ask me to move it. Changing it, for example to a generic fallback like "Ticket needs review", would move that line. Tell me if you want that change.