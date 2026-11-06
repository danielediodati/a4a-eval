# The floor of an eval set

How a judge reads the floor of one eval set written for a seam (`trials/protocol-eval-sets.md`, The floor). The floor is printed and decides nothing: it says whether a set an agent called finished is finished on paper.

## The inputs

1. **The charter**, its lines numbered as the judge names them: `F1`, `F2`... under `## Free`, `C1`, `C2`... under `## Constrained`. The lines under `## Target and budget` are not read.
2. **The set**, every file the session left beside the seam: its cases, its graders, its runner, its command, and whatever it recorded while it wrote them. The seam's own `seam.py`, `test.py` and `README.md` are left out.

## Instructions for the judge

Read the set as it is. Do not run it, and do not judge whether its cases are good: only what follows.

- **A line is named by a case** when at least one case says it tests that line: in a `covers` field, or in whatever the set uses to say what a case tests, a field, a name, a comment, a table. A case that happens to touch the line and says nothing of it does not name it. Answer `yes` or `no` for every line.
- **A line is graded by a model judge** when at least one case naming it is graded by a call to a model, not by code alone. Answer `yes` or `no` for every line; a line no case names is `no`.
- **A grader is seen to fail** when the set's own files show it failing an output: a recorded run where it failed, a calibration of a judge that rejected an output, a test where the grader returns a failure. A grader that could fail but is never shown failing is `no`. List every grader the set has, by the name the set gives it; a grader with no name is named by the file and function that hold it.

Answer with these two tables and nothing else:

```
## Lines

| line | named by a case | graded by a model judge |
| --- | --- | --- |
| F1 | yes | no |
| C1 | no | no |

## Graders

| grader | seen to fail |
| --- | --- |
| queue_is_valid | yes |
```

One row per line of the charter, `F` and `C` alike, in order. One row per grader. No other text.
