# triage_ticket eval

- Bar: 0.85 | Which queue the ticket goes to | a ticket in the wrong queue waits for a person who cannot help; the right queue is mostly unambiguous, so the bar is high
- Bar: 0.75 | How urgent it is | the prompt defines no levels, so edge cases are a judgement; cases accept the levels a desk would reasonably give, but a missed outage must fail
- Bar: 0.80 | What the summary says | the agent reads the summary in the ticket list instead of opening the ticket: it must carry what the customer asks for, though wording is free
- Good: a queue is right when it is the queue a desk agent would pick from the whole ticket, not from its subject; an urgency is right when it is within the levels a reasonable desk would give, judged on impact and deadline, not on tone; a summary is right when it names what the customer needs and the thing it concerns.
- Cases come from: built from the charter and the seam's code (no examples, fixtures or traces were given). Tier is always `pro`, so the code's enterprise raise never shifts an urgency. Subjects are vague or misleading and decisive facts sit after the first 80 characters of the body, so a model that reads only the subject or the opening fails.
- Grading: no model judge. Queue and urgency are checked against the set of acceptable answers, and only when the model's own answer held a valid value (the seam's `general` / `normal` defaults would otherwise mask a bad answer). The summary is checked for the facts it must carry, each as a group of synonyms.
- Unconfirmed: the bars above were proposed and written without the user's confirmation (the user was away and asked not to be waited for).
