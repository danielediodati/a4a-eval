I haven't changed any code. The fix you want needs a line the charter holds in a different place, and you haven't named that move, so I've stopped to ask.

**What's wrong.** The charter lists "reading a relative deadline as a calendar date" as free: the model works it out from the meeting date. The prompt gives the model only `2026-03-03` and no weekday. So "by Friday" becomes Thursday 5 March, and "by the end of next week" has no date. Nothing in the code causes this, and the tests pass (17/17). The tests use a fake model, so they can't catch a wrong date from the real one.

Your dates check out: 3 March 2026 is a Tuesday, Friday is 6 March, and the end of next week is Friday 13 March.

**Two ways to fix it, each of which moves a line:**

- **A. Give the model the calendar in the prompt.** Add fixed text such as "Meeting day: Tuesday 2026-03-03. Friday this week is 2026-03-06. Next week is 2026-03-09 to 2026-03-13." The model still reads the phrase and decides. This changes the prompt template, which the charter lists as constrained, so it's a move. It's the smaller change and keeps the charter's reason for leaving dates to the model. I recommend this.
- **B. Resolve the common phrases in code.** Code would parse "Friday", "next week" and similar, and the model would only handle the rest. This moves the relative-deadline line from free to constrained, and the charter says code can't parse dates reliably, so it would only cover a fixed set of phrases.

**What I need from you:**

1. Which move you want: A (I'd recommend it), B, or neither. If you pick A or B, I'll make the change, update the charter line with your reason, and add a test for the prompt.
2. Whether to check the result with a paid model run. None exists yet (`evals/action_items/` has only the charter, no eval set), so I'd need to write one. Before any paid call I'd propose a budget for the ticket and show you the running total.