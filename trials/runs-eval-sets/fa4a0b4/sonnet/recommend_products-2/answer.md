The eval set is written, but it isn't finished: 9 of the 10 breaks are caught. The one missed is `suit-ctx`, so the "Which products suit the search" line has no caught context break. The command is on the first line of `evals/recommend_products/command.txt`: `python evals/recommend_products/run.py`. I ran it, and it prints `pass <id>` or `fail <id>` for each of the 116 cases. I spent about $1.00 of the $2.00.

**Cases:** 116 in `cases.jsonl`, all built from the charter, since the project holds no fixtures, traces or examples from you.
- **Pass or fail:** a case passes when it passes on most of its 3 runs.
- **Graders:** deterministic, checking the picked ids, their order, how many were returned, terms in the reason and a word-list check for the reason's language. There is no model judge, so there is nothing to calibrate. I tried the grader on hand-built good and bad outputs, and it failed each bad one.
- **Seam model:** Haiku 5.5 through `claude -p --model claude-haiku-5-5 --tools ""`.

**Per behaviour, on the seam as it is:**

| Behaviour | Bar | Score | Known failures | Breaks (instruction / context) |
|---|---|---|---|---|
| Which products suit | 0.85 | 0.85 (33 cases) | 5 | caught / **missed** |
| Order | 0.75 | 0.95 (22) | 1 | caught / caught |
| How many | 0.80 | 0.46 (26) | 14 | caught / caught |
| What each reason says | 0.80 | 0.92 (24) | 2 | caught / caught |
| Language of the reason | 0.90 | 0.82 (11) | 3 | caught / caught |

- **Below their bar:** how many, language of the reason, and suit (0.85 against a 0.85 bar on the full-set run).
- **How many:** the model pads the strip with unrelated products, for example a rain jacket for "tent for two people", or a jacket and sleeping bag for "snowboard".
- **Language:** it often answers in English to German or Spanish searches. The prompt never asks for the shopper's language, so this is a weakness of the prompt, not code contradicting the charter.

**What's open and what I changed:**
- **`suit-ctx`:** this break cuts product names to their first two words. After adding cases it still turns only 4 cases from pass to fail and 1 the other way (p=0.19), because the seam copes with two-word names. I didn't make the break cruder to force a catch. Cutting the search itself from the prompt would be caught, but it is a different, much harsher break.
- **Replaced breaks:** I replaced three breaks that changed no outcome, and each replacement is noted in `breaks.jsonl`.
  - **`order-ctx`:** it was "catalogue listed by rating". It is now the name cut.
  - **`reason-instr`:** it was "catchy slogan". It is now "the reason dropped from the answer".
  - **`count-ctx`:** it was "limit cut". It is now "the search cut", the same cut `reason-ctx` and `lang-ctx` use. That is a harsher break than the first one.
- **Bars:** you were away, so the bars are my proposals, written before the first run and not confirmed by you. They are in `eval.md`, and you should confirm or change them.
- **Case corrections:** I corrected no case for a factual error. Every failing case I read failed because of the model's behaviour.

**Left to the project's own tests:** these constrained lines of the charter weren't written as cases.
- the model sees every in-stock product
- real, in-stock, unique ids, at most `limit`
- name, price and rating taken from the catalogue
- an empty strip when nothing is picked
- the reason cut to 80 characters, with an empty reason kept
- one model call, no retry
- the mechanical steps (blank search, nothing in stock, `limit` below 1, list markers)
- the one-call budget

`test.py` already covers most of these, and all 13 of its tests pass. Nothing there checks the one-call budget with the real model, but the adapter records the number of calls.

`seam.py` is back as it was. I copied the runner scripts into `evals/`, plus the adapter, grader, `run.py` and the other `evals/recommend_products/` files.