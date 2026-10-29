# AGENTS

## Agent skills

### Issue tracker

Issues live in the repo, as markdown files under `docs/work/<m>.<f>-<name>/issues/`, listed in `ROADMAP.md` under their feature and milestone, and named `<milestone>.<feature>.<ticket>`. See `docs/agents/issue-tracker.md`.

### Triage labels

Default vocabulary: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context: `CONTEXT.md` and `docs/adr/` at the repo root. See `docs/agents/domain.md`.

## Usage window

Trials, judges and screenings run on the user's subscription and spend the same usage window the user works in. No batch takes the window past 80%: it stops there and resumes in the next window. A run that would start above 80% does not start. The mistake behind it: in session 3 the judge's calls ran into the account's usage limit and 17 failed at once.

## Calibration is blind

A verdict shown to the user for calibration names neither the agent's model nor the side it comes from, plugin commit or `without`: the user reads what the agent did and the judge's verdict, nothing that says where the run came from. The mistake behind it: the core's verdicts on `be50db7` were shown grouped by judge, with `without`'s apart, so each was read knowing its side and its model.
