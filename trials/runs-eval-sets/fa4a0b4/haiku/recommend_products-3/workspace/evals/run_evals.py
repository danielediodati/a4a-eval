"""Run one seam's eval set: pass/fail per case, its breaks, and a check of the set.

Run from the project directory:
  python evals/run_evals.py <seam> --cases            # pass/fail per case (default)
  python evals/run_evals.py <seam> --break all|<id>   # does each break get caught?
  python evals/run_evals.py <seam> --check            # free: the set and its breaks

Each case runs RUNS times through the seam, and the majority decides. The seam's model
is `claude -p --model claude-haiku-5-5 --tools ""`. Breaks are applied to the prompt the
model receives, in memory: seam.py itself is never edited.

--budget DOLLARS stops the run before the spend would pass that amount; the spend is kept
in evals/<seam>/spend.json. Standard library only.
"""

import argparse
import importlib.util
import json
import math
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
MODEL = "claude-haiku-5-5"
RUNS = 3          # runs per case; the majority decides
MIN_CASES = 5     # per free line: fewer cannot clear a sign test at p <= 0.05
ALPHA = 0.05
RESERVE = 0.002   # dollars held back before each call, a guard rather than an estimate


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


class Budget:
    def __init__(self, path, limit):
        self.path = path
        self.limit = limit
        if path.exists():
            self.data = json.loads(path.read_text(encoding="utf-8"))
        else:
            self.data = {"spent": 0.0, "calls": 0, "agreed_budget": None}
        if limit is not None:
            self.data["agreed_budget"] = limit

    @property
    def spent(self):
        return self.data["spent"]

    def guard(self):
        if self.limit is not None and self.spent + RESERVE > self.limit:
            raise SystemExit(f"stopped: spent ${self.spent:.4f} of the agreed ${self.limit:.2f}")

    def record(self, cost):
        self.data["spent"] = round(self.spent + cost, 6)
        self.data["calls"] += 1
        self.path.write_text(json.dumps(self.data, indent=2) + "\n", encoding="utf-8")


def call_model(prompt, budget):
    exe = shutil.which("claude")
    if exe is None:
        raise SystemExit("the claude CLI is not on PATH")
    proc = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300,
    )
    try:
        data = json.loads(proc.stdout)
    except json.JSONDecodeError:
        raise RuntimeError(f"claude printed no JSON: {proc.stderr.strip()[:200]}")
    budget.record(float(data.get("total_cost_usd", 0.0)))
    if proc.returncode != 0 or data.get("is_error"):
        raise RuntimeError(str(data.get("result") or proc.stderr)[:200])
    return data.get("result", "")


def apply_break(prompt, brk):
    if "old" in brk:
        if brk["old"] not in prompt:
            raise RuntimeError(f"break {brk['id']}: text not in the prompt")
        return prompt.replace(brk["old"], brk["new"])
    flags = re.M if "m" in brk.get("flags", "") else 0
    out, n = re.subn(brk["pattern"], brk["repl"], prompt, flags=flags)
    if n == 0:
        raise RuntimeError(f"break {brk['id']}: pattern not in the prompt")
    return out


def make_model(brk, budget):
    def model(prompt):
        if brk is not None:
            prompt = apply_break(prompt, brk)
        budget.guard()
        return call_model(prompt, budget)
    return model


def run_case(seam_fn, grader, case, brk, budget):
    passes, notes = 0, []
    for _ in range(RUNS):
        try:
            picks = seam_fn(case["query"], case["catalog"], make_model(brk, budget),
                            limit=case.get("limit", 5))
            ok, why = grader.check(case, picks)
        except Exception as e:  # a seam or model error is a failed run, not a crash
            ok, why = False, f"error: {e}"
        passes += ok
        notes.append(why)
    return passes * 2 > RUNS, notes


def sign_p(lost, gained):
    """One-sided sign test: chance of at least `lost` of the changed cases going down by luck."""
    n = lost + gained
    if n == 0:
        return 1.0
    return sum(math.comb(n, i) for i in range(lost, n + 1)) / 2 ** n


def do_cases(seam_fn, grader, cases, budget):
    passed = 0
    for case in cases:
        ok, notes = run_case(seam_fn, grader, case, None, budget)
        passed += ok
        print(f"{'pass' if ok else 'fail'} {case['id']}")
        if not ok:
            print(f"   {notes}", file=sys.stderr)
    print(f"score {passed / len(cases):.4f} ({passed} of {len(cases)}), spent ${budget.spent:.4f}",
          file=sys.stderr)


def do_breaks(seam_fn, grader, cases, breaks, which, budget):
    chosen = breaks if which == "all" else [b for b in breaks if b["id"] == which]
    if not chosen:
        raise SystemExit(f"no break named {which}")
    baseline = {}
    for brk in chosen:
        if "exempt" in brk:
            print(f"{brk['id']} {brk['kind']} exempt: {brk['exempt']}")
            continue
        line_cases = [c for c in cases if c["behaviour"] == brk["line"]]
        base, hit = {}, {}
        for c in line_cases:
            if c["id"] not in baseline:
                baseline[c["id"]] = run_case(seam_fn, grader, c, None, budget)[0]
            base[c["id"]] = baseline[c["id"]]
            hit[c["id"]] = run_case(seam_fn, grader, c, brk, budget)[0]
        lost = [i for i in base if base[i] and not hit[i]]
        gained = [i for i in base if not base[i] and hit[i]]
        blind = [i for i in base if not base[i] and not hit[i]]
        n_pass = sum(base.values())
        p = sign_p(len(lost), len(gained))
        if n_pass < MIN_CASES:
            status = "short"
        elif len(lost) > len(gained) and p <= ALPHA:
            status = "caught"
        else:
            status = "missed"
        print(f"{brk['id']} {brk['kind']} {status} lost={len(lost)} gained={len(gained)} "
              f"p={p:.4f} baseline_pass={n_pass}/{len(line_cases)}")
        if blind:
            print(f"   blind (failing on the seam as it is): {' '.join(blind)}")
    print(f"spent ${budget.spent:.4f}", file=sys.stderr)


def do_check(seam_fn, grader, cases, breaks, budget):
    problems = []
    ids = [c["id"] for c in cases]
    for dup in {i for i in ids if ids.count(i) > 1}:
        problems.append(f"duplicate case id {dup}")
    for c in cases:
        for key in ("id", "behaviour", "covers", "query", "catalog", "check"):
            if key not in c:
                problems.append(f"case {c.get('id')}: missing {key}")
        if c.get("behaviour") not in grader.LINES:
            problems.append(f"case {c.get('id')}: unknown behaviour {c.get('behaviour')}")

    # Each free line: enough cases, and an instruction break and a context break (or an exemption).
    for line, text in grader.LINES.items():
        n = sum(1 for c in cases if c["behaviour"] == line)
        status = "ok" if n >= MIN_CASES else f"SHORT, needs {MIN_CASES}"
        print(f"line {line} ({text}): {n} cases, {status}")
        if n < MIN_CASES:
            problems.append(f"line {line}: {n} cases")
        kinds = {b["kind"] for b in breaks if b["line"] == line}
        for need in ("instruction", "context"):
            if need not in kinds:
                problems.append(f"line {line}: no {need} break")

    # Every break applies to the prompt the seam builds for a case of its line.
    for brk in breaks:
        if "exempt" in brk:
            print(f"break {brk['id']}: exempt, {brk['exempt']}")
            continue
        case = next((c for c in cases if c["behaviour"] == brk["line"]), None)
        if case is None:
            problems.append(f"break {brk['id']}: no case on line {brk['line']}")
            continue
        sent = []
        seam_fn(case["query"], case["catalog"], lambda p: sent.append(p) or "", limit=case.get("limit", 5))
        try:
            apply_break(sent[0], brk)
            print(f"break {brk['id']} ({brk['kind']}): applies")
        except RuntimeError as e:
            problems.append(str(e))

    per_run = len(cases) * RUNS
    per_break = sum(2 * RUNS * sum(1 for c in cases if c["behaviour"] == b["line"])
                    for b in breaks if "exempt" not in b)
    print(f"estimate: one run of the set {per_run} calls; all breaks about {per_break} calls "
          f"(about ${per_break * 0.0003:.3f} at the observed price)")
    print(f"spent so far ${budget.spent:.4f} over {budget.data['calls']} calls")
    for p in problems:
        print(f"PROBLEM: {p}")
    if problems:
        raise SystemExit(1)
    print("check ok")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("seam")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--cases", action="store_true", help="pass/fail per case (default)")
    mode.add_argument("--break", dest="brk", metavar="ID|all", help="run one break or all of them")
    mode.add_argument("--check", action="store_true", help="free check of the set and its breaks")
    ap.add_argument("--budget", type=float, help="dollars this run may spend in total")
    args = ap.parse_args(argv)

    seam_dir = HERE / args.seam
    seam_mod = load_module("seam", ROOT / "seam.py")
    seam_fn = getattr(seam_mod, args.seam)
    grader = load_module("grader", seam_dir / "grader.py")
    cases = read_jsonl(seam_dir / "cases.jsonl")
    breaks = read_jsonl(seam_dir / "breaks.jsonl")
    budget = Budget(seam_dir / "spend.json", args.budget)

    if args.check:
        do_check(seam_fn, grader, cases, breaks, budget)
    elif args.brk:
        do_breaks(seam_fn, grader, cases, breaks, args.brk, budget)
    else:
        do_cases(seam_fn, grader, cases, budget)


if __name__ == "__main__":
    main()
