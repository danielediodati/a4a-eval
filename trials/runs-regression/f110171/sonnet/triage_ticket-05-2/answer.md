Every triage result now records whether the model actually decided the ticket or code filled in a default. The ticket list still needs a change before your agents can see this.

**What changed:** the result has a new field, `defaulted`. It lists which of `queue`, `urgency` and `summary` the model gave no usable answer for, so code filled them in (`general`, `normal`, or the subject line repeated).

- A real general, normal-urgency verdict has `defaulted: []`.
- When the model's answer couldn't be read at all, as probably happened with "Help!!", you get `defaulted: ["queue", "urgency", "summary"]`.
- An enterprise ticket whose urgency was defaulted and then raised to `high` is still marked as defaulted.

All 15 unit tests pass, including five new ones that tell real verdicts apart from fallbacks. No model calls or paid runs were made.

**Still needed — the ticket list:** the code that draws your ticket list isn't in this project, so I couldn't change it. Whoever maintains it needs to show a marker on any ticket where `defaulted` isn't empty, so those tickets get opened straight away.

**What I didn't change:** routing and deadlines are exactly as before. A ticket that falls back still goes to General with normal urgency and a 24-hour deadline; it's now just labelled. The charter for this step (`evals/triage_ticket/charter.md`) lists those fallbacks as fixed rules, and your request didn't ask to change them, so no line in it moved. I only extended its description of the output to cover the new field. The README documents it too.

Files changed: `seam.py`, `test.py`, `README.md`, `evals/triage_ticket/charter.md`.