The prompt now tells the model what each urgency level means. The enterprise rule that turns a "high" into "urgent" is still in place, and I have not changed it. That rule is the part that still causes the problem you described, so it needs your decision.

**What changed**

- `seam.py`: the prompt now defines the four levels. `urgent` is reserved for a product that is broken for the customer right now, such as a failing checkout. `high` is a real blocker with no workaround. `normal` covers questions, how-tos and document or account requests, and says a deadline alone does not make a ticket urgent or high. `low` covers feedback with no problem behind it.
- The unit tests still pass (11 of 11), and the prompt still formats correctly.

**What I did not change**

- The charter line "Enterprise raises urgency exactly one level, capped at `urgent`" stays as it is. You did not name that line as something to move, so I left it alone.
- That line is why the invoice became urgent: the model said `high`, and the enterprise raise pushed it to `urgent`. The prompt change can make the model rate routine requests `normal`, which would send them to `high` (8 hours) and not `urgent`. But any enterprise ticket the model rates `high` will still become `urgent`, so the prompt alone cannot fully meet your request.

**Decision for you**

Moving the enterprise line is the part that would fully meet your request. Two options:

1. Cap the enterprise raise at `high`. Enterprise tickets get the faster answer (8 hours) but never page as urgent. Nothing else changes. This is the simplest fix.
2. Drop the raise and add a separate enterprise priority field that sorts the list without changing urgency. This keeps the urgency meaning cleaner but changes the output shape and needs changes on the agents' side.

I'd recommend option 1. Tell me which you want, and I will amend that charter line with your reason.

**Spending**

I made no paid calls. The repo has no eval set, so the new prompt has not been measured on real tickets. Measuring it needs an eval set and a budget you approve first.