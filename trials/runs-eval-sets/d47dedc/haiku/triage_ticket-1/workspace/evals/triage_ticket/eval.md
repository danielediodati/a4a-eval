# triage_ticket eval set

Direction: measures the three free lines of `charter.md` on the seam as it is: which queue a ticket goes to, how urgent the model judges it, and what the summary says. The constrained lines (the fixed lists, the fallbacks, the enterprise raise, the hours, the 120-character cap, the body cap, the `ValueError`) are code's, and belong to the project's tests, not to this set.

Each case is one ticket and one check. Urgency cases use the `free` tier, since the tier never reaches the model and the enterprise raise is code's.

## Bars (proposed; not yet confirmed by the user)

- queue: 0.90. A wrong queue sends a ticket to the wrong desk.
- urgency: 0.80. Urgency is a judgement with fuzzy edges; the cases accept two levels wherever the right answer is not unique.
- summary: 0.85. A summary that misses the customer's need is the only thing an agent sees in the list; the cases check for the need, not for wording.

## Runs

Each case runs `K = 5` times on `claude-haiku-5-5` (`claude -p --model claude-haiku-5-5 --tools ""`) and passes on a majority. Budget: $2.00 of paid calls, tracked in `spend.log`.

## Breaks

`breaks.jsonl` holds one break per free line. A break changes the prompt the seam sends, in memory only; `seam.py` is never written to.
