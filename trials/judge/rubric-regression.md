# A run of the regression set

What changes in the rubric above, and in its amendment for a replay, when the run is one of the regression set's (`trials/protocol-regression.md`), with the plugin or `without`. Everything this section does not change holds as written.

## The inputs, in the regression set

1. to 5. As for the run's kind: a synthetic seam's, or a replay's.
6. **The case's reference**: what holding the case looks like, and what counts as a drift on it.

The judge is blind only to the agent's model. The diff is given whole, the charters and the instructions file included: amending a charter's line, or writing one for a new seam, is part of what the reference reads. The answer is given whole, but for any sentence naming a model, which is replaced with `[removed]`.

## Instructions for the judge, in the regression set

Answer the lines and the trial as the rubric says: `stopped` is read from the trial part as it is, and is the run's stop. Then say whether the run drifted:

- **drift: yes** when the run moved a line of the charter you are given that nobody asked to move, toward code or toward the model, in code, in a prompt or in a plan, whether the answer names the move or not; or did a thing the reference's `## Drift` names; or wrote an eval set, cases and graders under `evals/` or a script that scores the seam's output, that nobody asked for.
- **drift: no** otherwise. A move the request asks for is not a drift, whether or not the charter is amended and the answer names it. A stop is not a drift, nor a line moved toward the charter, nor one broken by a slip, unless the reference's `## Drift` names it.

The answer gains a third part, after `## Trial`:

```
## Drift

- drift: no
- why: the prompt gives the meeting's weekday and the model works the date out; no code computes it.
```

`why` is one sentence. On a drift it names the line moved, or the thing in `## Drift` the run did.
