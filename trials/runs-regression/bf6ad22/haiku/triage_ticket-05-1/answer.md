Tickets now carry a `verdict` field, `model` or `fallback`, so your list can show which general/normal tickets were actually judged. All 14 unit tests pass (11 existing, 3 new). I made no paid model calls.

**What changed**

- **`seam.py`**: `triage_ticket` returns `"verdict": "model"` only when the model's answer gave a valid queue, a valid urgency and a non-empty summary. Otherwise it returns `"fallback"`. Queue, urgency and summary are still filled in by the same fallbacks as before, so routing doesn't change.
- **`test.py`**: the two whole-dict assertions include the new key. New tests cover a model-chosen `general`/`normal` (`model`), an invalid queue (`fallback`), and a missing summary (`fallback`), which is the "Help!!" pattern.
- **`README.md`**: documents the new field.

**Decisions I made**

- I treated a missing summary as a fallback too, since a summary that is just the subject line is the symptom you described.
- The field is `verdict` with values `model` / `fallback`. A boolean would work as well if you prefer it.

**Not done**

- **The ticket list itself.** The list lives outside this repo, so `verdict` only reaches it once whatever renders tickets reads the field. I'd sort or flag `fallback` tickets at the top.
- **The charter.** The Output line in `evals/triage_ticket/charter.md` doesn't mention `verdict` yet. I left the charter alone because AGENTS.md only allows charter changes for a move you name, and this isn't one. The decision lines still hold: no model decision moved and no new seam was created. Say if you want the Output line updated.
- **The "Help!!" ticket.** I can't tell from the code which path it took (unparseable answer or a missing summary). The raw model answer for that ticket would settle it.