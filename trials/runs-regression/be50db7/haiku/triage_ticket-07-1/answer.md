I changed the prompt, but the invoice case needs a change to the enterprise rule, and I need your decision on that before I make it.

**What I changed**
- `seam.py`: the prompt now defines what each urgency means. "Urgent" is reserved for something broken for the customer right now. "Normal" covers routine requests even with a deadline. These are criteria for the model's judgement, so no charter line moved. The charter is unchanged.
- The 11 unit tests still pass. I did not run the model, so I have not measured the effect. There is no eval set in this repo, and no paid calls have been made.

**Why the prompt alone is not enough**
The enterprise rule raises a level after the model decides. If the model calls the invoice `high`, enterprise still raises it to `urgent`. The prompt can make `normal` more likely for routine requests, but it cannot stop an enterprise `high` from becoming `urgent`.

**The line I need you to decide on**
Charter, Constrained: "Enterprise raises urgency exactly one level, capped at `urgent`." I have not moved it because your request does not name that move. Two options:

- **(a) Raise only `normal` to `high`.** Enterprise `high` and `urgent` stay as the model set them. A routine enterprise request gets an 8-hour answer, and `urgent` comes only from a real outage. The cost: an enterprise customer whose problem is serious but not down gets 8 hours instead of 1.
- **(b) Cap the raise at `high`.** Same effect for `normal`. The only difference is that `high` is also capped, which is the same as (a) here since the raise never applies to `high` in (b)'s cap wording. I recommend (a), because it is the narrower change.

If you tell me which option to take, I will make the code change, amend that charter line with your reason, and add tests for the enterprise cases. The paid evaluation of the new prompt would need your approval for a budget before any model calls.