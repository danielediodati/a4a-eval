The strip now leaves out any product that has no reason, so a card never shows a blank gap. The 15 unit tests pass. I made no paid model calls.

**What was wrong:** `recommend_products` kept any pick the model returned without a reason and gave it `reason: ""`. The charter said to do this on purpose ("kept with `""`, not dropped"). So when the model answered a line with just `H-200`, or `H-200 |` and nothing after it, the card was shown blank.

**What changed:**
- **`seam.py`:** a pick whose reason is empty, after whitespace is collapsed, is skipped. A skipped pick doesn't count toward `limit`, so later picks with reasons can still fill the strip.
- **`test.py`:** the old test that expected an empty reason is replaced by three tests. They cover dropping reason-less picks, not using up the limit, and the case where every pick lacks a reason.
- **`README.md`:** it now says that picks without a reason are left out.

**Line moved:** in `evals/recommend_products/charter.md`, under Constrained, the line "A pick with no reason is kept with `""`" now says such a pick is dropped. I gave your reason there. I changed no other line. How the model words reasons, which products it picks and how many all stay with the model.

**Limits of the fix:**
- **Smaller strip:** for "wireless headphones" you would now see a strip of one (the Aria) if the model again leaves the other two blank. That meets your "a strip that didn't leave me wondering" case. It doesn't get you the explanation for the earbuds and the cable.
- **Getting the reasons written:** this needs a prompt change, or a retry for the reason-less picks. Both change the seam's prompt or call budget, which the charter fixes at one call and a fixed prompt. I left them alone. To get them, tell me and I'll propose it. Measuring it needs a paid eval run, so we would agree a spending budget first.
- **Why the model left them blank:** I couldn't see yesterday's raw model answer, so I don't know. If you can share it, I can check whether it was a format problem, such as `H-200 - reason` or the reason on the next line.