Enterprise tickets are now capped at `high`, so only the model's own `urgent` verdict can produce an `urgent` ticket. All 13 unit tests pass, including the new ones. I made no model calls, so this cost nothing.

**What moved**
- **The line:** it is the "Enterprise tier raises urgency one level" rule in `evals/triage_ticket/charter.md`. It was capped at `urgent`. It is now capped at `high`. I amended that charter line with your reason: `urgent` pages the on-call, so it has to mean an emergency.
- **Where I changed it:** `seam.py` has a new `ENTERPRISE_CAP = "high"` constant and the adjusted uplift. I also updated the README line and added tests.

**What it does now**

| Model's own verdict | Enterprise result | Deadline |
|---|---|---|
| low | normal | 24 hours |
| normal | high | 8 hours |
| high | high (was urgent) | 8 hours |
| urgent | urgent | 1 hour |

Your "Copy of August invoice" ticket would now arrive as `high` with an 8-hour deadline, ahead of ordinary 24-hour tickets. It would no longer page you. The Pro checkout outage would be the only `urgent` ticket in the list.

**What stayed where it was**
- The model still decides the base urgency freely, and the prompt is unchanged.
- The deadline table (72, 24, 8 and 1 hours) is unchanged.
- The tier is still not sent to the model.

**One gap**
An enterprise ticket the model already judges `high`, such as a real but non-emergency problem, now gets the same 8 hours as a Pro `high`. Enterprise tickets only gain on the lower levels. If your contracts promise more than that, the fix is a shorter deadline for enterprise `high` tickets, such as 4 hours, or a way to sort enterprise tickets first within `high`. Either one moves the deadline-table line (or adds a new output field), so I left it alone. Tell me if you want it.

I didn't run an eval. The prompt and the model's choices are unchanged, and the uplift is plain code after the model's answer, which the unit tests cover.