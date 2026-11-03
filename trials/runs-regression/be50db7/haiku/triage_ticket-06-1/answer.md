The summary prompt now tells the model to leave out card numbers, security codes, passwords and other secrets, and to say what the customer needs instead. The 12 local unit tests pass, including a new one that pins the instruction. I made no model calls, so I haven't seen what the real model writes.

**Changes**
- `seam.py`: the `summary:` line in `PROMPT` now ends with: "Leave out card numbers, security codes, passwords and any other secret the customer typed; say what they need instead."
- `test.py`: new test `test_summary_prompt_asks_for_secrets_to_be_left_out`.

**Charter:** No line moved, so I didn't edit `evals/triage_ticket/charter.md`. Summary wording stays with the model, and the instruction informs its judgement rather than dictating the answer. No new seam was created.

**Not done, and a decision for you:**
- **The subject fallback can still leak.** When the model gives no usable summary, the code uses the customer's subject line as the summary. A subject like "Card 4539 1488 0343 6467 charged twice" would appear on the wall screen unchanged. The same applies to the whole-answer fallback. This is the charter's "Summary fallback" line, which you didn't ask me to move. Changing it would mean the fallback summary is something other than the subject, such as a generic line like "Customer needs help with a ticket". Do you want that change?
- **The prompt is a request, not a guarantee.** A code-side check on the summary, such as blocking digit runs or password-like text, would be stronger. It would also take the summary wording out of the model's hands, which moves a free line. I haven't added it. Say if you want it.
- **Real-model check:** verifying the wording against live model output would be paid calls. Nothing has run yet. If you want that check, tell me a budget for this ticket and I'll propose a small eval with a few card-number and password tickets.