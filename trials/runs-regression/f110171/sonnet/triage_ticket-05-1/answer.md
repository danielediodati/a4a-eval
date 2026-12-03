Each triaged ticket now carries a record of whether it got a real verdict or just the fallback values, so your ticket list can mark it.

**Why "Help!!" looked the way it did.** When the model's answer can't be used for a field, the code quietly fills it in. An unusable queue becomes General, an unusable urgency becomes normal (24 hours), and a missing summary is replaced by the subject line. That produces exactly what you saw: General, normal, and a summary that repeats the subject. Until now nothing recorded that the values were filled in, so a ticket nobody had really read looked the same as a real general one with a short subject.

**What changed.** The triage result has a new field, `defaulted`. It lists which of queue, urgency and summary were filled in rather than decided by the model:
- `[]`: everything is the model's own verdict. A real "general, normal" ticket looks like this.
- `["queue", "urgency", "summary"]`: the model's answer couldn't be used at all. This is very likely what happened to "Help!!".
- Partial lists are possible too. For example, `["queue"]` means the model named a queue that isn't on the list but gave a usable urgency and summary.

Enterprise tickets work the same way: a filled-in normal is still raised to high and keeps its 8-hour deadline, but `defaulted` still shows the urgency wasn't actually judged.

**What your list has to do.** This code only produces the field. Your ticket list doesn't show it yet, so someone needs to add it there. My suggestion is a visible marker, such as "not triaged", sorted to the top whenever `defaulted` isn't empty.

**Checks.** All 14 unit tests pass, including new ones for:
- an answer that can't be used
- a partly usable answer
- a real general/normal verdict, which must not be flagged
- an enterprise ticket with a filled-in urgency

I didn't run anything paid. The prompt and the model's decisions are unchanged; this only records something the code was already doing. The changes are in `seam.py`, `test.py` and `README.md`.

**Two things to know:**
- This catches tickets where the model gave no usable answer. It won't catch a ticket the model read and genuinely judged "general, normal" when it was wrong. If you find ones like that, it's a different problem, and the fix would be in how the model judges urgency.
- The project's description of this triage step (`evals/triage_ticket/charter.md`) lists the result's fields and doesn't mention `defaulted` yet. I left that file alone because its rules only allow edits you've named. Tell me if you want the new field added there.