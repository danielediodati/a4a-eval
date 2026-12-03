I added a privacy instruction to the summary line of the model prompt, but I haven't confirmed it changes what the model writes. The unit tests pass (12 of 12), and they only check that the prompt contains the instruction.

**What changed**
- `seam.py`: the `summary:` line of `PROMPT` now tells the model to leave out any card number, security code, password or other secret the customer typed, and to describe it instead. It gives your example wording: "a duplicate card charge", "a password that no longer works".
- `test.py`: one new test checks that the prompt carries that instruction.

**Seam and charter**
- This is the existing `triage_ticket` seam. The summary wording is listed as free, and the instruction is a criterion that informs the model's judgement, so no line moved.
- I didn't edit `evals/triage_ticket/charter.md` and no new seam was created.

**Not done, and why**
- **No model check.** There's no eval set yet, and any model run is paid, so I ran nothing that calls the model. The prompt instruction is the only protection, and it isn't guaranteed. Some secrets may still get through.
- **A code backstop would move a line.** A regex pass that strips card-like numbers would take the summary wording out of the model's hands, which moves the charter's free line. You didn't name that move, so I didn't make it. Tell me if you want it.
- **The subject fallback can leak.** When the model returns no summary, `summary` becomes the raw subject (`seam.py`, `or subject`). A subject like "Can't log in with password Tulip-Harbour-92" would show up unredacted. The charter lists "Missing summary becomes the subject" as constrained, so I left it alone. Changing it, for example to a generic line like "Ticket needs review", would move that line, and I'd need your go-ahead.

**Budget:** no paid calls so far, so the running total is 0.