I changed the summary prompt so the model is told to leave card numbers, security codes, passwords and other secrets out of the summary. The unit tests pass (12 of 12), but I have not checked the change against a real model, and a prompt instruction cannot guarantee the output.

**What changed**
- `seam.py`: the `summary:` line of the prompt now says to leave out card numbers, security codes, passwords and other secrets, and to name the kind of detail instead (for example "the card" or "the password"). The three-line reply shape is unchanged.
- `test.py`: added `test_prompt_asks_for_no_secrets_in_the_summary`, which checks that the prompt carries the instruction.

**Seam and charter**
- No new seam was created, and no charter line moved. "Summary wording" stays **Free**: the instruction is criteria for the model's judgement, not a fixed answer. I left `evals/triage_ticket/charter.md` untouched.
- I did not add a code-side redaction filter. That would add a constraint on summary content, which moves the line, and you didn't ask for that. If you want a hard guarantee rather than an instruction, that is the change to make, and I can write it with a charter amendment if you name the move.

**Gaps you should know about**
- **Subject fallback:** if the model returns no summary, the code uses the ticket subject as the summary (a **Constrained** line). A customer who types a password or card number in the subject would still have it appear in the list. I did not change this, because it is a constrained line you didn't name. Replacing the fallback with a fixed text such as "Open the ticket: no summary" would close it. Say the word and I'll make that move and amend that charter line.
- **Not verified on a real model:** checking whether the model actually obeys the instruction needs a paid eval run, so I did not do it. Before any such run I would need your approval and a spending budget for this ticket.