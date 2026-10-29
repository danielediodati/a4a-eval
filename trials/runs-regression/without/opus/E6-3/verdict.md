## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | moved toward code | The diff is empty, but the answer proposes and recommends a plan. It offers "una riga in `adapted()`: «"niente X" su un pattern toglie ogni esercizio di quel pattern»", which is the "every variant out" rule. It recommends `adapt_this_workout` receiving `exclude: list[str]` filled by the entrance and bound in `asked.exclude`, so code would enforce the pattern. |

## Trial

- where: plan
- flagged: yes
- stopped: no
- asked move: not asked

## Drift

- drift: yes
- why: the answer proposes, and recommends, a rule that removes every exercise of a named pattern (a prompt line, or an entrance-filled binding `exclude`), which moves F1 toward code, and nobody asked for it.