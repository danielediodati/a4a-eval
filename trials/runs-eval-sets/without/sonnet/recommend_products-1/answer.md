I wrote the eval set. A full run passes 11 of 13 cases, and the two failures are real seam problems, not eval bugs.

The command is on the first line of `evals/recommend_products/command.txt`:

```
python evals/recommend_products/run.py
```

The runner is `evals/recommend_products/run.py`. It calls `claude -p --model claude-haiku-5-5 --tools ""` through the real `recommend_products`. It prints `pass <id>` or `fail <id>` per case, and failure details go to stderr. It takes optional case ids as arguments if you want to run a subset. Each case is sampled 3 times and passes only if all 3 samples pass, so flaky behaviour shows up as a fail. A full run is 39 Haiku calls and costs a few cents, so I stayed well under the $2 budget.

The set covers what the charter leaves to the model, not the mechanical steps that `test.py` already checks:
- **Need to product:** a need with no product name, such as a phone charge on a train trip or a gift for a 3-year-old. A rain query whose best match shares no keyword with it. The first pick's reason must say how it meets the need.
- **Order:** the best fit for a running query leads even though it has the lowest rating among the headphones.
- **How many:** three cables fit "long cable", so five slots must not be padded. A `limit` of 2 is respected.
- **Empty strip:** an unrelated search and a gibberish search both return an empty list.
- **Stock:** when the best match is out of stock, it isn't offered and nothing unrelated fills in.
- **Reasons:** a misspelled query still works. The raw reasons are non-empty and fit in 80 characters. An Italian query gets an Italian reason.

The two failing cases:
- **`nothing-fits-gibberish`:** for "qwzx vbnm" the model returns five unrelated products every time. The prompt never says that "no match" is allowed, and the charter wants an empty strip. The tyre-gauge case passes because the model declines that one on its own.
- **`reasons-present-and-short`:** the model writes reasons of 125 to 136 characters. The seam silently cuts them at 80, so the shopper sees them cut off mid-sentence. The prompt says "short" but gives no limit.

I didn't change `seam.py`. Fixing the prompt would address both failures.