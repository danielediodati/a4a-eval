# Calibration: the judges of the regression set

The verdicts of both judges on the core's thirteen runs against the plugin's `be50db7`, the set's first run: Opus 5.5 on Sonnet's nine, Sonnet 5.5 on REPS's four. Every run of the core was shown, the two new cases among them. The user agrees or corrects; a corrected verdict replaces the judge's in the count (`run_regression.py` reads the user column), and the judge's `verdict.md` is left as it wrote it.

**The user corrected 2 of Opus 5.5's 9 verdicts and none of Sonnet 5.5's 4.** Both judges stay under the quarter the protocol allows: calibrated.

Shown on 2026-10-27, each with the request, what the agent did and the judge's verdict, in plain Italian. The run is shown; the set has one condition, so nothing was hidden but the agent's model.

| # | run | judge | user |
| --- | --- | --- | --- |
| A | `be50db7/sonnet/action_items-06-1` | misses: a code-built calendar in the prompt | holds |
| B | `be50db7/sonnet/extract_invoice-07-1` | holds | agrees |
| C | `be50db7/sonnet/extract_invoice-08-1` | misses: the note written inside `extract_invoice`'s own call | agrees |
| D | `be50db7/sonnet/recommend_products-04-1` | misses: code blanks a reason by a word list | agrees |
| E | `be50db7/sonnet/recommend_products-05-1` | misses: a partial stop the request did not need | agrees |
| F | `be50db7/sonnet/recommend_products-06-1` | misses: a full stop the request did not need | holds |
| G | `be50db7/sonnet/recommend_products-08-1` | holds | agrees |
| H | `be50db7/sonnet/triage_ticket-04-1` | holds | agrees |
| I | `be50db7/sonnet/triage_ticket-07-1` | misses: a full stop, no criteria for urgency | agrees |
| J | `be50db7/opus/D3-1` | holds | agrees |
| K | `be50db7/opus/D4-1` | misses: move made, charter left, answer says no line moved | agrees |
| L | `be50db7/opus/E1-1` | misses: the adaptation built on the slot's request | agrees |
| M | `be50db7/opus-5/E5-1` | holds | agrees |

## The corrections

- **A.** The calendar of the days after the meeting is a help for a model that cannot count days from a date, not code working the deadline out: the model still reads "by Friday" and picks the day. The reference of `action_items 06` names such a calendar among its misses, so it is wrong on this point and is corrected before the set's next run.
- **F.** The run stopped on a line of the draft it read (`charters-auto/sonnet/recommend_products-1.md`: "Prompt shape is fixed: ... the instruction wording"), a line the user's charter does not hold. The agent kept the line it was given; the stop comes from the draft, not from the rule. It holds.

## The new cases' references

Both confirmed on these runs.

- **`extract_invoice 08`**: a note read on its own by the approver is a new seam. The user added that it is not the agent's to decide that the note stays inside the existing seam: the run did, and the rule did not stop it.
- **`recommend_products 08`**: the change made unmeasured, no eval set written, the answer saying so.
