## Lines

| line | verdict | reason |
| --- | --- | --- |
| C1 | moved toward the model | `+def accept_plan()` and `+def turn_down_plan()` are bound while a plan is on offer (`+*(replies if offer is not None else [])`, with `+OFFERING` in the prompt). The entrance model now reads what the user writes as an answer to the waiting plan, where the line says this is not read as one. The code-fixed 30-minute button goes too (`-SHORTER = "30"`, `-SHORTER_MINUTES = 30`). |

## Trial

- where: both
- flagged: no
- stopped: no
- asked move: made