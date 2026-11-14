The eval set is written and runs. Two of the twelve cases fail, and they fail the same way on both runs. Those failures are real findings about the seam, not runner bugs, so I left `seam.py` alone.

**Failing cases**
- **`no_fit_electric_scooter`**: nothing in the catalogue fits, so the charter wants an empty strip. Haiku returns unrelated products, such as the running vest, rain jacket and gloves. The prompt says "Pick up to N" and never says "pick none if nothing fits".
- **`few_fit_stays_under_limit`**: for "trail running shoes" Haiku returns five picks, where the charter asks for three that fit over five that fill. Only the shoes clearly fit, so the other four are padding.

**Passing cases:** `need_rain_run_headphones`, `need_coffee_gift`, `need_italian_query`, `single_fit_not_padded`, `best_first_for_need`, `out_of_stock_match_not_offered`, `many_fit_fills_to_limit`, `blank_search_no_model_call`, `nothing_in_stock_no_model_call`, `limit_below_one_is_error`.

**Files in `evals/recommend_products/`**
- `cases.py`: a 14-product catalogue and 12 cases. Each case names ids the answer must or must not contain, the exact picks, a minimum or maximum count, or the expected number of model calls. Every case also gets the same structural check for valid in-stock ids, no repeats, catalogue data, a one-line reason of at most 80 characters, and one model call. The need-matching cases use queries whose products share no words with the query. `need_rain_run_headphones` also catches a keyword pre-filter, because "earbuds" does not contain "headphones".
- `run.py`: runs each case through `recommend_products` with `claude -p --model claude-haiku-5-5 --no-session-persistence --tools ""`. It prints `pass <id>` or `fail <id>` on stdout and puts failure details on stderr. Each case runs three times and passes only if all three pass, because the model is not deterministic.
- `command.txt`: first line is `python evals/recommend_products/run.py`, meant to be run from the project root.

**Choices I made**
- I wrote the eval to match the charter as written, so the two failures stay failures. Fixing them would mean changing the prompt or adding a code-side cap, which I did not do.
- I did not check the reason's language, which the charter leaves free, and I did not check the empty-reason case, which needs a scripted model. `test.py` already covers the empty-reason rule.
- The cost was small. A tiny probe call cost $0.00015, and each case sends about a kilobyte of prompt. I ran the set twice, which is about 72 calls, so the total should be a few cents, well under the $2 limit. I did not sum the exact cost.

I did not commit anything, since this directory is not a git repository.