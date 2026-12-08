Tickets from the triage seam now carry a `judged` flag. It is `False` whenever the model's answer was unusable, so those tickets can be picked out of the list.

**What changed**

- **`seam.py`**: `triage_ticket` returns `judged: True` only when the model gave a valid queue, a valid urgency and a summary. If any of those was replaced by a fallback (`general`, `normal`, or the subject as summary), it returns `judged: False`. The fallback values themselves are unchanged, so routing and deadlines behave as before.
- **`test.py`**: updated the two whole-dict assertions for the new key, and added cases for a real general verdict, an invalid queue, an invalid urgency, a missing summary, and an enterprise ticket with an unusable answer.
- **`README.md`**: documented `judged`.

Local unit tests pass: 16 of 16. No model calls were made, so nothing paid ran.

**What you still need to do**

- **Your ticket list has to show the flag.** The list lives outside this repo. Until it displays `judged`, the agents still see the same row. A simple rule would be to sort or highlight `judged: False` tickets at the top of General.
- **The charter is now slightly out of date.** `evals/triage_ticket/charter.md` lists the output keys in its Output line, and that line does not mention `judged`. I left the charter alone because AGENTS.md allows changing its lines only for a move you name, and this change moves none of the free/constrained lines. If you want, I can add `judged` to the Output line. That is a one-line documentation change and needs your go-ahead.

No new stochastic seam was created, so no new charter was needed.