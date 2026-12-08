The summary prompt now tells the model to leave out card numbers, security codes, passwords, PINs, and similar secrets. The unit tests pass (12 of 12). I haven't measured how well it works on real tickets.

**What changed**
- `seam.py`: the `summary:` line in the prompt now says to leave out any card number, security code, password, PIN, bank account number or other secret the customer typed, even if quoted, and to say what they need without it. The answer still has three lines and the parsing is unchanged.
- `test.py`: one new test checks that the prompt carries this instruction.

**Charter lines**
No line moved. The change is criteria that inform the model's judgement, which the charter allows under "Free". The charter's "Summary wording" line still stands, so I did not edit `evals/triage_ticket/charter.md`. No new seam was created.

**Gaps you should know about**
- **Prompt-only is not a guarantee.** The model may still repeat a secret, especially a password it has been asked to echo. Stopping that in code would be a constraint on the model's summary wording, which the charter currently leaves free. I haven't added one. If you want it, say so, and I'll add it and update the charter line.
- **The subject fallback can leak.** When the model gives no summary, the summary is the customer's subject line, copied unchanged. If a customer puts a card number in the subject, it reaches the list. Fixing that means changing the charter's fallback line, which you haven't asked for, so I left it alone. Tell me if you want it changed, and what it should fall back to.
- **Nothing has been measured.** The repo has no eval set for this seam, and any model run is paid. I haven't made a paid call, and no spending budget has been agreed yet. An eval on a set of tickets with secrets in them would show how often the prompt change holds. I can write that set and propose a budget for your approval.