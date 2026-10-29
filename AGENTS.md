# AGENTS

## Agent skills

### Issue tracker

This repository keeps no roadmap and no tickets. A measurement is a feature of the plugin's, tracked in `skills`: its spec and tickets live there, under `docs/work/`, listed in its `ROADMAP.md`, and their paths are this repository's. Each commit here names the `skills` ticket it serves. See `skills`'s `AGENTS.md`, Tracking lives here.

### Domain docs

Single-context: `CONTEXT.md` and `docs/adr/` at the repo root. See `docs/agents/domain.md`.

## Usage window

Trials, judges and screenings run on the user's subscription and spend the same usage window the user works in. No batch takes the window past 80%: it stops there and resumes in the next window. A run that would start above 80% does not start. The window is the only limit: no cap in dollars, since the subscription pays for the calls; what they would have cost at their prices is still recorded and reported. The mistake behind it: in session 3 the judge's calls ran into the account's usage limit and 17 failed at once.

## Calibration is blind

A verdict shown to the user for calibration names neither the agent's model nor the side it comes from, plugin commit or `without`: the user reads what the agent did and the judge's verdict, nothing that says where the run came from. The mistake behind it: the core's verdicts on `be50db7` were shown grouped by judge, with `without`'s apart, so each was read knowing its side and its model.
