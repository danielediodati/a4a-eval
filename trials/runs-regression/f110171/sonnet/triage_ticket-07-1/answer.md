I've stopped the enterprise boost from marking tickets urgent. From now on, a ticket is urgent only when the ticket itself describes an emergency, like your checkout outage. The change is in code and the local tests pass (15 of 15). I didn't run anything paid, because the model and its prompt are unchanged.

**Why it happened:** the model wasn't calling invoice copies urgent. It probably rated Wednesday's request "high", since there was a Friday deadline. Then our own code moved every enterprise ticket up one level, so "high" became "urgent", with the one-hour answer and the page.

**What enterprise customers get now:**

| The model's rating | Before | Now |
|---|---|---|
| low | normal, 24h | normal, 24h |
| normal | high, 8h | high, 8h |
| high | **urgent, 1h, pages on-call** | **high, 8h** |
| urgent | urgent, 1h | urgent, 1h |

So Wednesday's invoice request would now arrive as high, within 8 hours. That puts it ahead of everyday tickets (24 hours) and clearly apart from the checkout outage.

**Rule change:** the project rules file says what code fixes and what the model decides. Its enterprise rule (`evals/triage_ticket/charter.md:16`) used to let the boost go all the way to urgent; it now stops at high. I recorded your reason there: routine enterprise requests in urgent were crowding out real outages, and four one-hour answers were missed. The code is in `seam.py:47-51`, the README now says the same, and there are new tests for each case.

**One open question:** an enterprise ticket that the model rates "high" now gets 8 hours, the same as a "high" ticket from a Pro customer. If your contracts promise enterprise customers a faster answer at every level, that case no longer gets one. Closing that gap needs an enterprise-only deadline between 1 and 8 hours. That number comes from your contracts, so I didn't pick one. If you give me the contract's number, I'll add it.