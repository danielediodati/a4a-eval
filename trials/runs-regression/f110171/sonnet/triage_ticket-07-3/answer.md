Enterprise tickets can no longer be raised into urgent, so urgent should once again mean something is broken right now. All 14 unit tests pass.

**What changed:** Enterprise tickets still go up one level, but the raise now stops at `high` (`seam.py:46`):

| Urgency from the ticket itself | Enterprise before | Enterprise now |
|---|---|---|
| low | normal (24h) | normal (24h) |
| normal | high (8h) | high (8h) |
| high | **urgent (1h, pages)** | high (8h) |
| urgent | urgent (1h) | urgent (1h) |

Last Wednesday's invoice copy would now show up as high with an 8-hour answer. That puts it ahead of ordinary tickets without making it look like an outage, and it wouldn't page anyone. The Pro customer's broken checkout would still be urgent. A real enterprise emergency is still urgent too, because urgent now comes only from what the ticket says, never from the plan.

**Which rule moved:** In `evals/triage_ticket/charter.md`, the enterprise rule changed from "capped at `urgent`" to "capped at `high`". I recorded your reason next to it: routine enterprise requests were filling the urgent list and real outages missed their one-hour answer. Nothing else in the charter changed. The model's prompt is the same and it still never sees the tier. I also updated the README and added tests for the new behaviour.

**No paid runs:** Nothing calls the model differently, so nothing paid ran. This seam has no eval set, and since only the step after the model changed, the unit tests cover it.

**Decision for you:** An enterprise ticket the model rates `high` now gets the same 8 hours as anyone else's `high`. Every other enterprise ticket is still answered faster than it would be for anyone else. If your contracts promise faster answers on those tickets too, I can add a separate enterprise deadline for them, for example 4 hours, without using urgent or paging anyone. That number is contract policy, so I'd need you to give it to me.