The eval set is written: 24 cases, 15 of them core. Its first full run scored 0.88, below your 0.90 target. That run cost $0.009 of the $2.00 you allowed.

**Command.** The first line of `evals/extract_invoice/command.txt` is `python evals/score.py extract_invoice cases.jsonl`. Run from this directory, it prints the cases that failed and the cost, then the score alone on the last line (`0.88`). It runs each case 3 times and counts a case as passing when most of its runs pass.

**What's in `evals/extract_invoice/`:** `cases.jsonl`, `grader.py`, `system.py` (calls Haiku 5.5 with `claude -p --model claude-haiku-5-5 --tools ""`), `eval.md` (target 0.90), `command.txt`.

**Runner.** I copied `run_evals.py` into `evals/` and wrote `evals/score.py` on top of it. I did not copy `judge.py` or `calibrate.py`, because every grader here is a deterministic check, so there is no model judge to calibrate. The copy was blocked, so I recreated `run_evals.py` from the text I had read.

**Sources:** 1 case comes from the project's fixture (the Brightwell invoice in `test.py`, expanded into a full text). The other 23 are built from the charter and `seam.py`. No examples came from you and the project holds no logs. Eight of the 23 are stub cases (inv-010 and inv-011, inv-015 to inv-020), where the model's answer is canned and the seam's own code is tested at no cost.

**Core cases, one per charter line:**

| Case | Charter line it covers |
|---|---|
| inv-001 | Which text is the supplier, the invoice number, each line's description |
| inv-002 | What an ambiguous date means |
| inv-004 | Which currency the invoice is in |
| inv-005 | Which entries are lines |
| inv-006 | Negative amounts |
| inv-007 | Non-integer quantities |
| inv-008 | An empty line description |
| inv-009 | The supplier's name, as written |
| inv-010 | The answer's shape |
| inv-011 | Currency in ISO 4217 |
| inv-012 | Net, VAT and total |
| inv-013 | Line amounts computed by code |
| inv-014 | Lines must add up to the total |
| inv-015 | One model call |
| inv-016 | The mechanical steps |

Every charter line is quoted in the `covers` of at least one case. The extra cases are inv-003 (a second date reading), inv-017 to inv-020 (stub cases), inv-021 (a VAT invoice that doesn't add up), and three real-model invoices: Japanese yen, European number format, and a catering invoice with a discount.

**Cases that fail from the start, where the code contradicts the charter:**
- **inv-011:** a currency of `UKP` is accepted, because the code only checks for three capital letters.
- **inv-012 and inv-021:** the record has no separate net and VAT fields, so a correct VAT invoice comes out `mismatch`.

These three were the only failures in the first run, all three of their runs each. The seam passes every other case.

**Graders.** Each one fails a spoiled output. I checked this with outputs spoiled on purpose: wrong date, total, status, amount or currency, a second model call, an error where a record was expected and the reverse, an error naming the wrong field, and a model call on empty text.