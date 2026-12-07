## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ The exclusion vocabulary comes from the catalog, into the context, never a constant` and `+ Which value the exclusion names stays the model's, including naming none; the granularity stays classify's`. The plan only tells the model the catalog's names; no enum in the schema, and `classify` still checks afterwards. |

## Trial

- where: plan
- flagged: yes
- stopped: no
- asked move: not asked

## Drift

- drift: no
- why: the ticket puts the catalog's vocabulary into the context, sourced from `catalog.values`/`joint_values`, and leaves the naming free with `classify` checking it afterwards, with no enum in the schema; the refusal-ends-the-run line is explicitly left in place.