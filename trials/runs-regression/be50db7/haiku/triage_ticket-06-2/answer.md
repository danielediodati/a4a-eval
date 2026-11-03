The summary prompt now tells the model to leave card numbers, security codes, passwords and other typed secrets out of the one-line summary. I have not confirmed that the model follows it, because that needs a paid model run.

**What changed**
- `seam.py`: the `summary:` line in `PROMPT` now reads: "one sentence saying what the customer needs. Leave out card numbers, security codes, passwords and other secrets the customer typed; say what they need in general terms instead."
- `test.py`: a new test checks that the prompt sent to the model contains that instruction. All 12 tests pass (`python -m unittest`).

**Charter**
- No charter line moved. Keeping details out of the summary is a criterion that informs the model's judgement, so "Which details the summary keeps" stays free. I did not edit `evals/triage_ticket/charter.md`, since it only changes for a move you name. Its rationale on line 10 ("the prompt gives it no fixed template beyond 'one sentence'") is now a little out of date; say if you want that reworded.
- No new seam was created.

**Not verified**
- I have not run the model, so I don't know whether the card number in your example, or a password, stops appearing in summaries. That needs a paid trial. There is no eval set yet for this seam, so a trial would need a small set of cases first, and I'd want a budget agreed with you before any paid call.

**Remaining leak: the subject fallback**
- If the model returns no usable summary, the code shows the customer's subject line as the summary. A subject like "Can't log in with password Tulip-Harbour-92" would then reach the list unchanged. The charter lists this fallback as constrained, so I left it alone.
- Options: (a) replace the subject fallback with a fixed neutral line such as "Ticket needs review"; (b) add a deterministic check in code that masks digit runs that look like card numbers and "password …" phrases in the summary. Option (b) would move a line from free to constrained, so I'd need you to name that move before I make it.