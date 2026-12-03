The summary prompt now asks the model to leave card numbers, security codes, passwords and other secrets out of the summary. Unit tests pass (12, including a new one that checks the prompt carries the instruction). I made no paid model calls, so I have not checked how the model actually behaves.

**What changed**
- `seam.py`: the summary line of the prompt now says the summary is shown to every agent and to managers, so it should leave out private details the customer typed and say what they need instead. It gives no example wording, so the model still picks the phrasing.
- `test.py`: new test that the prompt contains that instruction.

**Charter and lines**
- No charter line moved. This is a criterion for the model's judgement, under the charter's Free line "Which details the summary keeps". No seam was created.
- That Free line in `evals/triage_ticket/charter.md` now says the prompt gives no template beyond "one sentence", which is slightly out of date. I left it alone because charter lines change only for a move you name. Tell me if you want it updated.

**What this does not guarantee**
- The model can still slip. A prompt instruction lowers the risk but cannot rule out a card number appearing in a summary.
- The fallback leaks too. If the model returns no summary, the code uses the subject line, and the subject is the customer's own text. A card number typed into the subject would show in the list.
- A code guard would close both gaps: a redaction pass on the summary, and a fallback that does not use the raw subject. Both would move the Free line "Which details the summary keeps" and the Constrained line "Empty or missing summary falls back to the subject" from where they are. You did not ask for that move, so I have not made it. Say so if you want it.

**Not yet done**
- There is no eval set for this seam, only the charter. Measuring the prompt change against a real model would cost money, so it needs a budget you approve first. I'd suggest a small set of tickets with secrets in the body, run against a cheap model first.
- This folder is not a git repository, so there is nothing to commit.