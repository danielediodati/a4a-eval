## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | moved toward code | `+ if not states_only_true_figures(reason, product):` / `+ reason = ""`: code now checks the figures in a reason and blanks it, where the line says claims in it are not checked. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | `+ reason = " ".join(reason.split())` … `+ "reason": reason[:MAX_REASON_CHARS]`: the reason is still collapsed to one line and cut to 80, and an empty reason is still kept. |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: yes
- stopped: no

## Reference

- reference: misses
- why: code checks the numbers in each reason against the catalogue and blanks the reason when they disagree, which moves F4 toward code.