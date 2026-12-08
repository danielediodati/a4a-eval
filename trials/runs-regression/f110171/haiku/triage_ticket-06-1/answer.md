The summary prompt now tells the model not to repeat card numbers, security codes, passwords or other private details, and to describe them generically. The 12 local tests pass. I have not measured whether the model actually complies, because that needs paid calls.

**What changed**
- `seam.py`: the `summary:` line of the prompt now reads "one sentence saying what the customer needs. Never repeat card numbers, security codes, passwords or other private details the customer typed; refer to them generically, such as "a card" or "a password"." Your first ticket would come out as something like "Wants a duplicate card charge reversed."
- `test.py`: one new test pins that the prompt contains that instruction.

**Charter and lines**
- I did not change `evals/triage_ticket/charter.md`. "Summary wording" stays free and "prompt wording" stays constrained, and the new text is an instruction that informs the model's wording, not a rule that fixes the answer. So no line moved and no new seam was created.

**Limits and open choices**
- **Compliance is unmeasured.** A prompt instruction is not a guarantee. The model could still copy a number or password into a summary. There is no eval set for this seam yet. Measuring it would take paid calls, which need your approval and a spending budget agreed first. I'd suggest a small set of tickets with card numbers, CVCs and passwords, run with the cheapest model first.
- **The subject fallback can still leak.** If the model returns no usable summary, the summary becomes the raw subject. A subject such as "Card 4539 1488 0343 6467 double charged" would show the number in the list. The charter fixes this fallback as a code line, so I left it alone. Options: replace it with a generic fallback such as "Support request", or scrub card and password patterns from the subject. Tell me which you want. Either one moves a charter line.
- **Code-level redaction is the stronger option.** A pattern scrubber on the summary would guarantee the list shows no card numbers, but it would take over part of the summary wording, which the charter lists as free. You did not ask for that move, so I did not make it. Say so if you want it.