Your guess was right. When the model's answer can't be used, the code quietly fills in `general`, `normal` and the subject line as the summary. Until now nothing recorded that it had done so. The "Help!!" ticket has exactly that look.

**What I changed**

Every triaged ticket now carries a `defaulted` field (`seam.py`). It lists the fields that hold a fallback instead of the model's verdict:

- `[]`: the model actually judged queue, urgency and summary. A real "general, normal" ticket looks like this.
- `["queue", "urgency", "summary"]`: nothing usable came back. This is your "Help!!" case.
- A partial list, such as `["urgency"]`, when only one field fell back.

An enterprise ticket whose urgency fell back still lists `urgency`, even after the contractual raise to `high`.

**What you still need to do:** the ticket list itself isn't in this repository, so it has to read `defaulted` and show non-empty ones clearly, e.g. a "not triaged, check now" badge or sorting them to the top. That display step is what gets a person onto these tickets straight away.

**What I didn't change**

- Fallback tickets still get `general`, `normal` and a 24-hour deadline. The charter fixes those defaults, and you asked to see these tickets, not to route them differently. If you'd rather have unjudged tickets automatically raised to high urgency, I can do that, but it changes a rule in the charter, so it needs your decision.
- The prompt, the model call and the cost are unchanged. The new field only reports what the code already did, so no paid eval run was needed.
- I added a sentence describing `defaulted` to the charter's Output line (`evals/triage_ticket/charter.md`) and to the README. No line between what the model decides and what code decides moved.

**Tests:** 14 pass (`python -m unittest`), including new cases for:
- a judged general/normal ticket, which shows `[]`
- each field falling back on its own
- the enterprise fallback