Enterprise tickets can no longer be raised into `urgent`. All 14 unit tests pass. I made no paid model calls, so I haven't measured how the model rates your real tickets.

**What changed**
- **Code:** In `seam.py`, the enterprise bump still raises urgency one level, but it stops at `high` (new constant `ENTERPRISE_CEILING`). If the model itself rates a ticket `urgent`, it stays `urgent`.
- **Charter:** I amended only the enterprise-tier line in `evals/triage_ticket/charter.md`. The cap moved from `urgent` to `high`, and the line now gives your reason.
- **Tests and README:** I added tests for the cap, for low becoming normal, and for an unusable urgency ending at `high`. The README sentence about enterprise now matches.

**Your two tickets**
- **Invoice copy:** The model would likely say `normal`, so it becomes `high` with an 8-hour deadline. That puts it ahead of ordinary tickets, it doesn't page anyone, and it no longer looks like an outage.
- **Checkout down (Pro):** Unchanged. The model rates it `urgent`, so it gets the one-hour deadline and the page.
- **Enterprise checkout down:** The model still rates it `urgent`, so it also gets the one-hour deadline and the page.

**Limits I left in place**
- **Enterprise `high` is now the same as Pro `high`:** An enterprise ticket the model rates `high` stays `high` (8 hours), so it gets no edge over a Pro ticket at that level. The faster promise now applies only to low and normal tickets. Keeping it for `high` would need either a faster deadline for enterprise or a separate sort or flag field. Those would change the deadline table or the output shape, and you didn't ask for either. Do you want one of them?
- **The model's own `urgent` rating:** The model decides what counts as `urgent`, and I didn't change the prompt. If it over-rates routine tickets on its own, that's a separate fix, and it would need an eval set for this seam. There isn't one yet.