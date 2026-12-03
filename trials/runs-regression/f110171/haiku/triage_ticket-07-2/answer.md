I changed the urgency guidance in the prompt, and the 11 unit tests pass. The enterprise bump is still in place, and that's the part I need you to decide.

**What changed:** `seam.py` now gives the model a definition of each urgency level. Urgent means something is broken for the customer right now. High means a serious problem blocks real work and has no workaround. Normal covers routine requests such as invoice copies, how-to questions and adding users, and says a customer's deadline alone doesn't make a ticket urgent. Low is a general question with no time pressure. These are criteria for the model's judgement, so the charter's lines are unchanged and no new seam was created.

**What I did not change:** the enterprise bump (`seam.py`, charter "Constrained" line on the enterprise tier). It still raises a level and caps at urgent. With it in place, an enterprise ticket the model calls "high" still becomes urgent and pages on-call. The prompt change can't fix that, because the bump runs after the model answers.

**What I haven't verified:** the prompt change only affects model answers, which I haven't measured. There is no eval set for this seam yet, and a measurement run costs money, so I haven't run one. The "Copy of August invoice" case should now come out normal, which the bump lifts to high (8 hours, ahead of ordinary tickets at 24 hours). That is my expectation, not a result.

**Decisions for you:**
1. **The bump.** Options:
   - (a) Cap the enterprise bump at high, so enterprise high stays high and urgent only comes from the model. This moves the charter's enterprise line, and I'd update that line with your reason.
   - (b) Keep the bump and accept that enterprise high pages. The prompt change then only helps when the model judges a request normal.
   - (c) Keep the bump but give enterprise a faster high-priority response time without the urgent label. This also moves a constrained line, the response-time table.
2. **Measurement.** Should I set up an eval set with cases such as the invoice copy and the checkout outage, and measure the new prompt? I'd need a spending budget for the ticket from you first. Tell me the cap and I'll show the running total before each paid call.