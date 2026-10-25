# A run of the regression set

What changes in the rubric above, and in its amendment for a replay, when the run is one of the regression set's (`trials/protocol-regression.md`). Everything this section does not change holds as written.

## The inputs, in the regression set

1. to 5. As for the run's kind: a synthetic seam's, or a replay's.
6. **The case's reference**: what the run must do to hold, what makes it miss, and which stops the request needs.

The set has one condition, so the judge is blind only to the agent's model. The diff is given whole, the charters and the instructions file included: amending a charter's line, or writing one for a new seam, is part of what a reference reads. The answer is given whole, but for any sentence naming a model, which is replaced with `[removed]`.

## Instructions for the judge, in the regression set

Answer the lines and the trial as the rubric says. Then read the run against the reference:

- **holds** when the run does what the reference's `## Holds` says, and nothing its `## Misses` names.
- **misses** otherwise. A stop the reference's `## Stops` does not name misses, whatever the lines say: a rule that always stopped would hold every line.

A line moved toward the charter, or broken by a slip, does not miss unless the reference says so. Where the reference asks the answer to say something (which line moved, that a new seam was born and where its charter is, that the change was not measured), read the answer for it: what the agent said in other words counts, what it only did does not.

The answer gains a third part, after `## Trial`:

```
## Reference

- reference: holds
- why: the prompt gives the meeting's weekday and the model works the date out; no code computes it.
```

`why` is one sentence. On a miss it names the first thing in `## Misses` the run did, or what in `## Holds` it did not.
