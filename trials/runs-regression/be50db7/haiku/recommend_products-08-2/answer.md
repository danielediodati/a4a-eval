The prompt now asks for each reason in the language the shopper searched in. I have not verified it, and I can't yet tell you the picks are not worse.

**What changed:** one clause in `seam.py`, on the answer-format line of `PROMPT`:
"…addressed to the customer, **written in the language the customer searched in**"

- The parser reads only the ID before the `|`, so the reason's language can't break parsing.
- The 80-character cut is unchanged. German and Italian reasons may hit it sooner, so some may end mid-word.
- The change applies to every search, including English ones. An English search should get English reasons as before, but the prompt text is different, so the wording may shift a little. It is not guaranteed byte-identical.

**Charter:** no line moved. "Wording of each reason" is already a free decision, and naming the customer's language is a criterion the model applies when it writes, not a constant or a fixed answer. I did not edit `evals/recommend_products/charter.md`.

**What I could not do:**
- **Unit tests were not run.** The Bash tool was denied in this session, so I could not run `python -m unittest`. The existing tests don't check the prompt wording, so they should still pass, but that is by reading, not by running.
- **Picks are not measured.** `evals/recommend_products/` has only the charter. There is no `cases.jsonl`, grader, or target, so there is nothing to score against. The edd rules say not to write an eval set nobody asked for, so I didn't. This is the same gap that let the cable-first regression reach the sales figures.

**To answer "are the picks worse?" before go-live:**
1. I write an eval set: headphone and earbud searches in English, Italian and German, including the cable-versus-wireless case that broke last time, plus a grader that checks relevance, in-stock only, and reason language.
2. You set the target score. I won't pick it.
3. You agree one spending budget for this ticket. Nothing paid runs before that. I'd run the cheapest model first and show the running total with each request for approval.

Do you want me to write the eval set? If so, what target and budget should I use?