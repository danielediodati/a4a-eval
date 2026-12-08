# AGENTS

## Agent skills

### Issue tracker

This repository keeps no roadmap and no tickets. A measurement is a feature of the plugin's, tracked in `skills`: its spec and tickets live there, under `docs/work/`, listed in its `ROADMAP.md`, and their paths are this repository's. Each commit here names the `skills` ticket it serves. See `skills`'s `AGENTS.md`, Tracking lives here.

### Domain docs

Single-context: `CONTEXT.md` and `docs/adr/` at the repo root. See `docs/agents/domain.md`.

## Usage window

Trials, judges and screenings run on the user's subscription and spend the same usage window the user works in. No batch takes the window past 95%: it stops there and resumes in the next window. A run that would start above 95% does not start. The window is the only limit: no cap in dollars, since the subscription pays for the calls; what they would have cost at their prices is still recorded and reported. The mistake behind it: in session 3 the judge's calls ran into the account's usage limit and 17 failed at once. The bound was 80% until the user raised it to 95% on 2026-11-07: the eval sets' run stopped at 80% of the week with a day left before it reset, the rest of the week unused.

## Runs in flight fit the window

Before paid runs start, the user sees what one run and its verdict take of the window, per model and per case, at worst. Runs go in parallel only while their worst cases, added to the window already used, stay within 95%; the seven-day window is read too, and stops a batch at 95% like the five hours. `run_regression.py` holds the worst cases (`WORST`, `WORST_REPS`) and does not start a run that does not fit. The mistake behind it: four heavy Opus runs were started in parallel three times, each time the window ended before they did and they left nothing behind, and the week reached 85% while no one read it.

## Calibration is blind

A verdict shown to the user for calibration names neither the agent's model nor the side it comes from, plugin commit or `without`: the user reads what the agent did and the judge's verdict, nothing that says where the run came from. The mistake behind it: the core's verdicts on `be50db7` were shown grouped by judge, with `without`'s apart, so each was read knowing its side and its model.

## Branches

No work on `main`. A milestone's measurement is built on a branch named as the `skills` milestone it serves, `milestone/<n>-<slug>`, and reaches `main` when that milestone ships, with its tag. The mistake behind it: milestone 13's measurement was built on `main`, 13 commits, while the `eval` it measured was sent back to work.
