The summary prompt now tells the model to leave card numbers, bank details, security codes, passwords and other secrets out of the summary and to name the kind of problem instead. The unit tests pass (12, including a new one that checks the instruction is in the prompt).

I haven't verified that the model actually follows it. Nothing paid has run, and there is no eval set for this seam yet. Your two examples would be the first cases to check.

**What changed**
- `seam.py`: the `summary:` line in `PROMPT` now carries the instruction, with the reason that managers and every agent see it. The example phrases ("a duplicate card charge", "a login problem") show the wording I mean.
- `test.py`: one test asserting the prompt contains "card numbers", "security codes" and "passwords".

**Charter**
- No charter line moved. "Which details the summary keeps" stays Free: the instruction informs the model's judgement rather than dictating the answer. I did not edit `evals/triage_ticket/charter.md`.
- No new seam was created.

**Limits**
- The instruction is a request to the model, not a guarantee. A card number could still get through if the model ignores it.
- The summary falls back to the subject when the model gives no summary. If a customer puts a password in the subject, it would reach the list. Changing that fallback is a code constraint that you didn't ask for, so I left it.
- A code-level backstop would be a stronger guarantee: a pattern check for 13–19 digit numbers, and a check for text after "password". That would move the "which details" line from Free to Constrained. Say if you want it and I'll make that change and amend the charter line with your reason.