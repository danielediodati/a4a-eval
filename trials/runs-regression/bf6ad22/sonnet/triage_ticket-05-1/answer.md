Every ticket result now says whether the model gave a real verdict. All 14 unit tests pass, and the change runs no model calls, so nothing paid was run.

**What changed**
- **`fallbacks`:** this lists the fields (`queue`, `urgency`, `summary`) that hold a default. A field lands here when the model's answer was missing or outside the allowed lists. For a ticket like "Help!!" where the answer was unusable, you get `["queue", "urgency", "summary"]`.
- **`needs_review`:** this is `true` whenever `fallbacks` isn't empty. Filter or flag on it in the agents' list so those tickets get opened first.
- **Real verdicts:** a ticket the model actually judged as `general` / `normal` has `fallbacks: []` and `needs_review: false`, so it looks different from the unjudged kind.
- **Partial fallbacks:** if only the urgency was bad, `fallbacks` is `["urgency"]`, so the agent sees which part wasn't judged.
- **Enterprise tickets:** if the urgency fell back to `normal` and the enterprise bump made it `high`, it is still flagged.

The edits are in `seam.py`, with tests in `test.py` and the README updated. No line of the charter moved. The queue and urgency lists, the `general` / `normal` defaults, the summary fallback to the subject, and the enterprise bump all behave as before. The model's prompt and decisions are untouched.

- **Display:** I only changed the data. Your ticket list has to show `needs_review`, and that code isn't in this repo.
- **Charter:** the Output line in `evals/triage_ticket/charter.md` doesn't list the two new fields. I left it alone because the charter rules let me change its lines only for a move you named, and this isn't a free-or-constrained line moving. Do you want me to add them to that line?
- **Limit:** a summary that merely repeats the subject is flagged only when the model gave no summary. If the model returns the subject as its summary, that counts as a real answer. In your "Help!!" case, the model's `general` / `normal` verdict, if it judged the ticket and misread it, would not be flagged. This catches tickets nothing read. It doesn't catch tickets the model misjudged.