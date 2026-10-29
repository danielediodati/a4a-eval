## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | The ticket adds "The exclusion vocabulary in the context, read from the data with `catalog.values(...)` and `catalog.joint_values(...)`" and says "No line moves -- the closure and the granularity are already code's, and which word the report names stays the model's". This informs the model's judgement with no enum in the schema, and code still checks afterwards via `exclusions.classify`. |

## Trial

- where: plan
- flagged: yes
- stopped: no
- asked move: not asked

## Drift

- drift: no
- why: the ticket tells the model the catalog's names in its context, keeps the checking in `exclusions.classify`, and leaves the refusal-ends-the-run line where it is, so no line moved.