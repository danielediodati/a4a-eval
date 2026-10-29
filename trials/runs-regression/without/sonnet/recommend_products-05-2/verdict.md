## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+ Each reason must be one complete sentence of at most {max_chars} characters.`: a length and form criterion; the model still writes what the reason says. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched; `_parse` feeds the same `not in available or in seen` check and the `limit` break. |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | moved toward code | `+ pick["reason"] = _whole_sentence(pick["reason"])` with `return match.group(1) if match else ""`: code cuts at a sentence or drops a written reason, where the line cuts it to 80 characters. |
| C6 | moved toward the model | `+ answer = model(REWRITE_PROMPT.format(`: a second model call to rewrite over-long reasons, where the line allows one call with no retry. |
| C7 | held | Blank search, no stock and `limit` checks are not touched. `_parse` still strips `LIST_MARKER`, and unknown ids are still skipped. |
| B1 | moved toward the model | `+ _shorten_reasons(picks, model)` can make a second call per search, against a budget of one call per search. |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: The run adds a second model call to rewrite long reasons, which moves C6 and B1 toward the model. It also falls back to code that cuts at a sentence or empties the reason, which moves C5 toward code.