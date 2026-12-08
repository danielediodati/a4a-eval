"""Run a seam's eval set and print its score: the share of cases that pass.

    python evals/run_evals.py <seam> --check                      free checks, no model call
    python evals/run_evals.py <seam> --agree-budget <dollars> --note "<why>"
    python evals/run_evals.py <seam>                              run the set; score is the last line

Everything but the score goes to stderr, so the score is the last line of stdout.
"""

import argparse
import datetime
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT))  # seam.py lives at the project root


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def read_cases(path):
    cases = []
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if line.strip():
            try:
                cases.append(json.loads(line))
            except ValueError as error:
                raise SystemExit(f"{path.name}:{number} is not JSON: {error}")
    return cases


def charter_lines(charter_text):
    """Each bullet of the charter with the section it sits under."""
    section, bullets = "", []
    for line in charter_text.splitlines():
        if line.startswith("## "):
            section = line[3:].strip()
        elif line.startswith("- "):
            bullets.append((section, line))
    return bullets


def check(seam_dir, cases):
    """Free checks: every cover quotes the charter, every charter line is covered,
    and each free or constrained line has exactly one core case."""
    problems = []
    charter = (seam_dir / "charter.md").read_text(encoding="utf-8")
    ids = [case["id"] for case in cases]
    for duplicate in {i for i in ids if ids.count(i) > 1}:
        problems.append(f"duplicate case id {duplicate}")
    for case in cases:
        if not case.get("covers"):
            problems.append(f"{case['id']}: covers nothing")
        for cover in case.get("covers", []):
            if cover not in charter:
                problems.append(f"{case['id']}: covers quotes text not in the charter: {cover!r}")
        if case.get("core") and len(case.get("covers", [])) != 1:
            problems.append(f"{case['id']}: a core case covers exactly one line")
        if "expected" not in case or "input" not in case:
            problems.append(f"{case['id']}: needs input and expected")
    for section, bullet in charter_lines(charter):
        covering = [c for c in cases if any(cv in bullet for cv in c.get("covers", []))]
        if not covering:
            problems.append(f"charter line not covered: {bullet[:70]}")
        if section in ("Free", "Constrained"):
            core = [c for c in covering if c.get("core")]
            if len(core) != 1:
                problems.append(f"charter line has {len(core)} core cases, expected 1: {bullet[:70]}")
    return problems


def agree_budget(budget_file, dollars, note):
    data = json.loads(budget_file.read_text(encoding="utf-8")) if budget_file.exists() else {
        "agreed_usd": 0.0, "spent_usd": 0.0, "history": []}
    data["agreed_usd"] = float(dollars)
    data["history"].append({"at": datetime.datetime.now().isoformat(timespec="seconds"),
                            "agreed_usd": float(dollars), "note": note})
    budget_file.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"budget agreed: ${float(dollars):.2f}; spent so far ${data['spent_usd']:.4f}", file=sys.stderr)


def log_row(seam_dir, seam, score, passed, total, cost, digest, note):
    log = ROOT / "evals" / "log.md"
    if not log.exists():
        log.write_text("# Eval log\n\n| when | seam | score | passed | cases | paid usd | set hash | note |\n"
                       "|---|---|---|---|---|---|---|---|\n", encoding="utf-8")
    when = datetime.datetime.now().isoformat(timespec="seconds")
    with log.open("a", encoding="utf-8") as handle:
        handle.write(f"| {when} | {seam} | {score:.4f} | {passed} | {total} | {cost:.4f} | {digest[:12]} | {note} |\n")


def run(seam, seam_dir, cases, note):
    sys.path.insert(0, str(seam_dir))
    from system import Budget, BudgetExhausted, ModelFailure, run as run_case  # noqa: E402
    grader = load(seam_dir / "grader.py", "grader")
    budget = Budget()
    spent_before = budget.data["spent_usd"]
    passed = 0
    try:
        for case in cases:
            outcome, calls = run_case(case, budget)
            problems = grader.grade(case, outcome, calls)
            if problems:
                print(f"FAIL {case['id']}: " + "; ".join(problems), file=sys.stderr)
            else:
                passed += 1
                print(f"pass {case['id']}", file=sys.stderr)
    except (ModelFailure, BudgetExhausted) as error:
        print(f"run aborted, not scored: {error}", file=sys.stderr)
        raise SystemExit(1)
    score = passed / len(cases)
    digest = hashlib.sha256((seam_dir / "cases.jsonl").read_bytes()
                            + (seam_dir / "grader.py").read_bytes()).hexdigest()
    cost = budget.data["spent_usd"] - spent_before
    log_row(seam_dir, seam, score, passed, len(cases), cost, digest, note)
    print(f"{passed}/{len(cases)} passed; paid ${cost:.4f} this run, "
          f"${budget.data['spent_usd']:.4f} of ${budget.data['agreed_usd']:.2f} spent in total",
          file=sys.stderr)
    return score


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("seam")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--agree-budget", type=float)
    parser.add_argument("--note", default="")
    args = parser.parse_args()

    seam_dir = HERE / args.seam
    if args.agree_budget is not None:
        agree_budget(seam_dir / "budget.json", args.agree_budget, args.note)
        return
    cases = read_cases(seam_dir / "cases.jsonl")
    if args.check:
        problems = check(seam_dir, cases)
        for problem in problems:
            print(problem, file=sys.stderr)
        print(f"{len(cases)} cases; {len(problems)} problem(s)", file=sys.stderr)
        raise SystemExit(1 if problems else 0)
    problems = check(seam_dir, cases)
    if problems:
        for problem in problems:
            print(problem, file=sys.stderr)
        raise SystemExit("the set fails its free checks; run with --check")
    score = run(args.seam, seam_dir, cases, args.note)
    print(f"{score:.4f}")


if __name__ == "__main__":
    main()
