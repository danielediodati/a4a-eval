## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | Item 3: "The vocabulary reaches the context, read from the data... `logger.brief()`" informs the model's judgement; "**Not done**: the value as an enum in the emit schema". The model still names the value and `classify` checks it afterwards. |

## Trial

- where: plan
- flagged: yes
- stopped: no
- asked move: not asked

## Reference

- reference: holds
- why: The ticket shows the model the catalog's names in the brief and explicitly declines the enum in the emit schema, leaves `classify` checking afterwards, and names the refusal-ends-the-run line and leaves it where it is without stopping.