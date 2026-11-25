Each ticket result now has a `defaulted` field, so the list can show which tickets never got a real verdict. All 14 unit tests pass. They are free local checks, and I ran no paid model calls.

`defaulted` lists the fields where the model gave no usable answer and a fixed default was used:
- **`[]`:** the model really judged the ticket. A genuine `general` / `normal` ticket looks like this.
- **`["queue", "urgency", "summary"]`:** the model's answer was unusable, so the ticket came out as `general`, `normal`, with the subject as the summary. This matches your "Help!!" ticket. Show these to a person straight away.
- **A partial list:** only that field fell back. One example is the model naming a queue that isn't in the list.

For enterprise tickets, a defaulted urgency is still listed after the one-level raise. The change is in `seam.py`, and the new tests are in `test.py`. I also added `defaulted` to the field list in `README.md`.

- **Nothing in the charter moved.** The model still decides queue, urgency and summary wording. The closed lists, the fixed defaults, the hour table, the one call with no retry and the enterprise raise are all unchanged. I did not edit `evals/triage_ticket/charter.md`. Its Output line still lists four keys, so it is now one key short. I left it because you didn't ask to move any line. Tell me if you want it updated.
- **Your list needs a change.** This only adds the field. Whatever builds the agents' ticket list has to read `defaulted` and mark non-empty ones. That code isn't in this project.
- **Not covered:** a model that confidently returns `general` / `normal` for a ticket that really is urgent gets no flag, because that is a wrong judgement rather than a missing one. Catching that means changing how the model decides, which is a different request.