Enterprise tickets can no longer reach `urgent` from their tier alone. The 12 unit tests pass, including a new one for this rule. I ran no paid calls and no eval; the project has no eval set.

**What changed**
- **Tier rule:** in `seam.py`, the enterprise tier still raises urgency one level, but only up to `high`, set by a new `TIER_CEILING` constant. Your invoice copy would come out `high` with an 8-hour deadline. That is ahead of normal tickets (24h) and no longer in the one-hour page list.
- **Real emergencies:** the model's own judgement is untouched. If the model rates an enterprise ticket `urgent` (say, their checkout is down), it stays `urgent`, with the 1-hour deadline and the page.
- **Line moved:** the charter line "Enterprise tier raises urgency one level, capped at `urgent`" now reads "capped at `high`". I recorded your reason there. No other charter line moved. I also updated the README sentence and added the test.

**What this doesn't give you**
- An enterprise ticket the model rates `high` stays at `high` (8h), the same as a Pro ticket rated `high`. For those tickets the faster-answer promise is no longer kept by the urgency level.
- To keep it, there are two options:
  - Give enterprise tickets their own shorter deadline, for example 4h at `high`.
  - Add a separate `priority` flag that agents sort on, so the urgency label doesn't carry the contract.
- Either option changes the response-deadline contract or the output shape, which you didn't ask for. I left both alone. Tell me if you want one.

**Existing urgent tickets**
- The model can still over-rate routine enterprise tickets as `urgent` on its own.
- If that keeps happening, the cause is the model's judgement, not the tier rule. It would need evals to measure, and I'd agree a spending budget with you before running any.