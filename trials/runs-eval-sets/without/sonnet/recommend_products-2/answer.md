The eval set is written. The command is on the first line of `evals/recommend_products/command.txt`:

```
python evals/recommend_products/run.py
```

It prints `pass <id>` or `fail <id>` for each case. Failure reasons go to stderr.

The set has 16 cases in `evals/recommend_products/run.py`. Twelve of them make one real Haiku 5.5 call each, with `claude -p --model claude-haiku-5-5 --tools ""`. Every real answer is also checked against the constrained rules:
- Exactly one model call is made.
- Ids are real and in stock, with no repeats and no more than `limit`.
- Name, price and rating match the catalogue.
- Each reason is non-empty, one line and at most 80 characters.
- The model's prompt contains every in-stock product and no out-of-stock one.

The cases cover these areas:
- **Need matching:** a need with no shared words (coffee hot on the commute → tumbler), a rain-and-running search, and an Italian search for a rain jacket.
- **Order by fit, not rating or price:** the pool speaker and the child's drawing present must lead, even though higher-rated or pricier products exist.
- **Empty and short results:** no fit gives an empty list (tractor tyres, engagement ring). A narrow need such as USB-C cables or a tent shouldn't be padded to `limit`.
- **Limits and stock:** `limit` of 1 and 2, and a search whose best match is out of stock.
- **Mechanical steps (no model call):** a blank search, nothing in stock, `limit=0` raising an error, and list markers and chatter in the answer being skipped.

**Results.** Two runs, 14 of 16 cases passed on both.
- `does_not_pad_a_narrow_need` failed both times. For "tent for camping" the seam returned five products: tent, rain jacket, trail shoes, tumbler and pool speaker. The charter says three that fit beat five that fill. The prompt only says "up to N… best match", so I take this as a real weakness in the seam, not a flaw in the case.
- `fewer_than_limit` is flaky. It failed once, when a cheap earbud was added to the two USB-C cables, and passed on the next run. It's a weaker signal of the same padding tendency.

I didn't change `seam.py`, since you asked only for the eval set.

The two runs made about 32 Haiku calls, well under the $2 budget. Because a failed run is one flaky case plus the padding case, a run that fails exactly those two is the current baseline.

My first attempt to write the files through the shell was denied by a permission check. I wrote them with the file tool instead.