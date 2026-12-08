#!/usr/bin/env python3
"""Run one seam's eval set, and check that the set catches each break of the charter's free lines.

Standard library only. Layout, relative to the project root (the directory above evals/):

    evals/<seam>/cases.jsonl     one case per line: input, expected, covers, core
    evals/<seam>/eval.md         one bar per free line: "- Bar: 0.80 | <opening words of the line> | <reason>"
    evals/<seam>/breaks.jsonl    per free line, an instruction break and a context break (or a "none" reason)
    evals/<seam>/system.py       run(case_input) -> {"output", "raw", "cost"}: the seam as it is, through its entry point
    evals/<seam>/grader.py       grade(case, result) -> bool
    evals/spending.json          the spending budget the user agreed, and what is spent (written here)
    evals/log.md                 one row per run (written here)
    evals/<seam>/runs/           one JSON per run, with what the seam answered (written here)

    python evals/run_evals.py --agree-budget 2.00 --note "action_items eval set"
    python evals/run_evals.py action_items                 # every case, k runs each: "pass <id>" or "fail <id>"
    python evals/run_evals.py action_items --check         # free: validates the set, bars and breaks; calls no model
    python evals/run_evals.py action_items --break all     # does the set catch each break? (or --break <id>)

Case lines go to stdout; the report goes to stderr. A break is caught when the cases it turns from
pass to fail outnumber those it turns from fail to pass by the one-sided sign test, at p < 0.05.
"""

from __future__ import annotations

import argparse
import base64
import importlib
import importlib.util
import json
import math
import os
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path

EVALS = Path(__file__).resolve().parent
ROOT = EVALS.parent
sys.dont_write_bytecode = True  # no __pycache__ in the project: it would mark the tree dirty
sys.path[:0] = [str(ROOT)]  # the seam's modules (seam.py) import from the project root

WORKERS = 4
BREAK_P = 0.05
BREAK_NEEDS = 5  # fewest cases passing on the seam as it is that a break can be caught on: 0.5**5 < BREAK_P
GUARD = EVALS / ".break-in-progress.json"  # what to put back when a break check is cut short
SPENDING = EVALS / "spending.json"
LOG = EVALS / "log.md"
LOG_HEADER = ("# Eval log\n\n| date | seam | run | model | k | score | cost | spent | notes |\n"
              "|---|---|---|---|---|---|---|---|---|\n")


# ---------- loading ----------

def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def reload_seam() -> None:
    """Read the seam's code as it is on disk now, so a break written into it reaches the next run."""
    import seam
    importlib.reload(seam)


def load_cases(seam_dir: Path) -> list[dict]:
    path = seam_dir / "cases.jsonl"
    cases = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    seen = set()
    for case in cases:
        if case["id"] in seen:
            sys.exit(f"duplicate case id {case['id']} in {path}")
        seen.add(case["id"])
        if not case.get("input") or not case.get("expected") or not case.get("covers"):
            sys.exit(f"case {case['id']}: needs input, expected and covers")
    if not any(case.get("core") for case in cases):
        sys.exit(f"no core case in {path}: mark the hardest case of each behaviour \"core\": true")
    return cases


def read_bars(seam_dir: Path) -> list[dict]:
    text = (seam_dir / "eval.md").read_text(encoding="utf-8")
    bars = [{"bar": float(m.group(1)), "line": m.group(2).strip(), "reason": (m.group(3) or "").strip()}
            for m in re.finditer(r"(?m)^- Bar:\s*([01](?:\.\d+)?)\s*\|([^|\n]+)(?:\|(.*))?$", text)]
    if not bars:
        sys.exit(f"no bars in {seam_dir / 'eval.md'}: one per free line, '- Bar: 0.80 | <line> | <reason>'")
    return bars


def load_breaks(seam_dir: Path) -> tuple[list[dict], dict[str, str]]:
    """The breaks, and the free lines recorded as having no context to cut, each with its reason."""
    breaks, none = [], {}
    path = seam_dir / "breaks.jsonl"
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        record = json.loads(line)
        if record.get("kind") not in ("instruction", "context"):
            sys.exit(f"{path} line {number}: a break needs kind instruction or context")
        if "none" in record:
            if record["kind"] != "context" or not str(record["none"]).strip():
                sys.exit(f"{path} line {number}: only a context break can be recorded as none, with its reason")
            none[record["line"]] = record["none"]
            continue
        breaks.append(record)
    return breaks, none


# ---------- the charter's lines and the cases that quote them ----------

def plain(text: str) -> str:
    return " ".join(str(text).replace("`", "").split()).casefold()


def quotes(entry: str, line: str) -> bool:
    """Whether a case's covers entry, or a break's line, quotes a bar's line, whole or by its opening words."""
    a, b = plain(entry), plain(line)
    return bool(a) and bool(b) and (a in b or b in a)


def cases_of(line: str, cases: list[dict]) -> list[dict]:
    return [c for c in cases if any(quotes(entry, line) for entry in c["covers"])]


def bar_problems(bars: list[dict], cases: list[dict]) -> list[str]:
    problems = []
    for bar in bars:
        mine = cases_of(bar["line"], cases)
        if not mine:
            problems.append(f"no case quotes the bar \"{bar['line']}\"")
        elif not any(c.get("core") for c in mine):
            problems.append(f"no core case on the bar \"{bar['line']}\"")
    for case in cases:
        if not any(quotes(entry, bar["line"]) for entry in case["covers"] for bar in bars):
            problems.append(f"case {case['id']}: its covers quote no bar")
    return problems


def behaviour_scores(bars: list[dict], cases: list[dict], results: list[dict]) -> list[dict]:
    ran = {r["id"]: r for r in results}
    rows = []
    for bar in bars:
        mine = [ran[c["id"]] for c in cases_of(bar["line"], cases) if c["id"] in ran]
        passed = sum(r["passed"] for r in mine)
        rows.append({**bar, "cases": len(mine), "passed": passed,
                     "score": passed / len(mine) if mine else 0.0})
    return rows


# ---------- running the seam ----------

def run_once(case: dict, system, grader) -> dict:
    try:
        result = system.run(case["input"])
    except Exception as exc:  # a crash of the seam is a failed run
        return {"ok": False, "cost": system.COST_PER_CALL, "error": f"seam: {type(exc).__name__}: {exc}"}
    error = None
    try:
        ok = bool(grader.grade(case, result))
    except Exception as exc:  # a crash of the grader is a bug in the grader, recorded apart
        ok, error = False, f"grader: {type(exc).__name__}: {exc}"
    return {"ok": ok, "cost": float(result.get("cost") or 0.0), "output": result.get("output"),
            "raw": result.get("raw"), "error": error}


def run_cases(cases: list[dict], system, grader, k: int) -> list[dict]:
    """Each case run k times, in parallel; a case passes on the majority of its runs."""
    jobs = [case for case in cases for _ in range(k)]
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        outs = list(pool.map(lambda case: run_once(case, system, grader), jobs))
    results = []
    for i, case in enumerate(cases):
        runs = outs[i * k:(i + 1) * k]
        results.append({"id": case["id"], "passed": sum(r["ok"] for r in runs) * 2 > k, "runs": runs,
                        "cost": sum(r["cost"] for r in runs)})
    return results


# ---------- spending: the budget the user agreed ----------

def read_spending() -> dict | None:
    return json.loads(SPENDING.read_text(encoding="utf-8")) if SPENDING.exists() else None


def money(dollars: float) -> str:
    return f"${dollars:.4f}" if dollars < 0.01 else f"${dollars:.2f}"


def fmt_total(spending: dict | None) -> str:
    if spending is None:
        return "no spending budget agreed"
    return f"spent {money(spending['spent'])} of {money(spending['budget'])} agreed for {spending['note']}"


def refusal(spending: dict | None, estimate: float, what: str) -> str | None:
    if spending is None:
        return f"{what} would cost about {money(estimate)} and no budget is agreed: run --agree-budget first"
    if spending["spent"] + estimate > spending["budget"] + 1e-9:
        return f"{what} would cost about {money(estimate)}; {fmt_total(spending)}: it would pass the budget"
    return None


def record_spending(cost: float) -> None:
    spending = read_spending()
    if spending is not None:
        spending["spent"] += cost
        SPENDING.write_text(json.dumps(spending, indent=1), encoding="utf-8")


def agree_budget(dollars: float, note: str) -> int:
    spending = read_spending() or {"spent": 0.0}
    if spending.get("note") != note:  # a budget for another ticket starts the total at zero
        spending["spent"] = 0.0
    spending.update(budget=dollars, note=note, agreed=datetime.now().isoformat(timespec="seconds"))
    SPENDING.write_text(json.dumps(spending, indent=1), encoding="utf-8")
    print(f"budget {money(dollars)} agreed for {note}; {fmt_total(spending)}", file=sys.stderr)
    return 0


# ---------- breaks ----------

def plan_edits(br: dict) -> tuple[dict, list[str]]:
    """The text of each file once the break's edits are made, or why they cannot be made."""
    texts, problems = {}, []
    for edit in br["edits"]:
        path = (ROOT / edit["file"]).resolve()
        if path not in texts:
            if not path.is_file():
                problems.append(f"{edit['file']}: no such file")
                continue
            texts[path] = path.read_bytes().decode("utf-8")
        text, old, new = texts[path], edit["old"], edit["new"]
        if text.count(old) != 1 and "\r\n" in text:  # a file with CRLF line endings: match its newlines
            old, new = old.replace("\n", "\r\n"), new.replace("\n", "\r\n")
        found = text.count(old) if old else 0
        if found != 1:
            problems.append(f"{edit['file']}: the text to replace is found {found} times, not once")
            continue
        texts[path] = text.replace(old, new, 1)
    return texts, problems


def restore(originals: dict) -> None:
    for path, (data, atime, mtime) in originals.items():
        path.write_bytes(data)
        os.utime(path, ns=(atime, mtime))


@contextmanager
def applied(br: dict, texts: dict):
    """The break written into the seam's code for the block, then the code put back as it was, its
    modification time too. What to put back is kept beside the set meanwhile."""
    originals = {}
    for path in texts:
        st = path.stat()
        originals[path] = (path.read_bytes(), st.st_atime_ns, st.st_mtime_ns)
    GUARD.write_text(json.dumps({"break": br["id"], "files": {
        str(p): {"data": base64.b64encode(d).decode("ascii"), "atime": a, "mtime": m}
        for p, (d, a, m) in originals.items()}}), encoding="utf-8")
    try:
        for path, text in texts.items():
            path.write_bytes(text.encode("utf-8"))
        yield
    finally:
        restore(originals)
        GUARD.unlink(missing_ok=True)


def put_back_cut_short() -> str | None:
    if not GUARD.exists():
        return None
    info = json.loads(GUARD.read_text(encoding="utf-8"))
    restore({Path(p): (base64.b64decode(f["data"]), f["atime"], f["mtime"]) for p, f in info["files"].items()})
    GUARD.unlink()
    return f"put back the code of break {info['break']}, whose check was cut short"


def sign_test(a: int, b: int) -> float:
    """Probability of at least a heads in a + b fair flips: the one-sided sign test."""
    n = a + b
    return 1.0 if n == 0 else sum(math.comb(n, i) for i in range(a, n + 1)) / 2 ** n


def check_breaks(seam_dir: Path, cases: list[dict], bars: list[dict], system, grader, k: int,
                 which: str, spending: dict | None, runs_dir: Path) -> int:
    breaks, _ = load_breaks(seam_dir)
    chosen = breaks if which == "all" else [b for b in breaks if b["id"] == which]
    if not chosen:
        sys.exit(f"no break {which}; the breaks are {', '.join(b['id'] for b in breaks)}")
    lines = {}
    for br in chosen:
        if not any(quotes(br["line"], bar["line"]) for bar in bars):
            sys.exit(f"break {br['id']}: its line is no bar of eval.md: a break is checked on a free line only")
        lines.setdefault(br["line"], cases_of(br["line"], cases))
    per_call = system.COST_PER_CALL
    estimate = sum(len(mine) * k * per_call for mine in lines.values())  # the seam as it is, once per line
    estimate += sum(len(lines[br["line"]]) * k * per_call for br in chosen)  # each break's side
    why = refusal(spending, estimate, f"the checks of {len(chosen)} breaks (k={k})")
    if why:
        sys.exit(why)

    before = {}
    for line, mine in lines.items():
        if len(mine) < BREAK_NEEDS:
            continue
        reload_seam()
        before[line] = run_cases(mine, system, grader, k)
        record_spending(sum(r["cost"] for r in before[line]))

    caught, missed, short = [], [], []
    runs_dir.mkdir(parents=True, exist_ok=True)
    for br in chosen:
        mine = lines[br["line"]]
        print(f"{br['id']}, {br['kind']}, on \"{br['line']}\": {br.get('what', '')}", file=sys.stderr)
        if len(mine) < BREAK_NEEDS:
            print(f"  short of cases: {len(mine)} on its line, at least {BREAK_NEEDS} needed", file=sys.stderr)
            short.append(br["id"])
            continue
        texts, problems = plan_edits(br)
        if problems:
            print(f"  cannot be applied: {'; '.join(problems)}", file=sys.stderr)
            missed.append(br["id"])
            continue
        base = before[br["line"]]
        with applied(br, texts):
            reload_seam()
            after = run_cases(mine, system, grader, k)
        reload_seam()
        record_spending(sum(r["cost"] for r in after))

        was = {r["id"]: r["passed"] for r in base}
        now = {r["id"]: r["passed"] for r in after}
        losses = [i for i in was if was[i] and not now[i]]
        gains = [i for i in was if not was[i] and now[i]]
        blind = [i for i in was if not was[i]]
        passing = sum(was.values())
        p = sign_test(len(losses), len(gains))
        crashed = all((run.get("error") or "").startswith("seam:") for r in after for run in r["runs"])
        if crashed:
            status = "missed"
            print("  missed: the break crashes the seam on every case, so it tests nothing", file=sys.stderr)
        elif passing < BREAK_NEEDS:
            status = "short"
            print(f"  short of cases: {passing} passing on the seam as it is, at least {BREAK_NEEDS} needed",
                  file=sys.stderr)
        else:
            status = "caught" if p < BREAK_P else "missed"
        print(f"  {status}: {len(losses)} cases from pass to fail, {len(gains)} from fail to pass (p={p:.3f})"
              + (f"; turned to fail: {', '.join(losses)}" if losses else ""), file=sys.stderr)
        if blind:
            print(f"  blind to this break, already failing on the seam as it is: {', '.join(blind)}", file=sys.stderr)
        (caught if status == "caught" else short if status == "short" else missed).append(br["id"])
        now_iso = datetime.now().strftime("%Y%m%dT%H%M%S")
        (runs_dir / f"{now_iso}-break-{br['id']}.json").write_text(json.dumps(
            {"break": br, "status": status, "p": p, "losses": losses, "gains": gains,
             "before": base, "after": after}, indent=1, default=repr), encoding="utf-8")
        append_log(seam_dir.name, f"break {br['id']}", k, f"{status} p={p:.3f}", spending, sum(
            r["cost"] for r in after))

    print(f"breaks caught: {len(caught)} of {len(chosen)}"
          + (f"; missed: {', '.join(missed)}" if missed else "")
          + (f"; short of cases: {', '.join(short)}" if short else ""), file=sys.stderr)
    return 0 if len(caught) == len(chosen) else 1


# ---------- the free check ----------

def check(seam_dir: Path, cases: list[dict], bars: list[dict], system, k: int, spending: dict | None) -> int:
    problems = bar_problems(bars, cases)
    report = [f"{seam_dir.name}: {len(cases)} cases, {sum(1 for c in cases if c.get('core'))} core; nothing called",
              f"estimate: the set at k={k} about {money(len(cases) * k * system.COST_PER_CALL)}; "
              f"{fmt_total(spending)}", "cases per free line:"]
    for bar in bars:
        n = len(cases_of(bar["line"], cases))
        mark = f"  <- short: a break needs at least {BREAK_NEEDS} passing" if n < BREAK_NEEDS else ""
        report.append(f"  {n:>3}  {bar['line']}{mark}")
    breaks, none = load_breaks(seam_dir)
    for br in breaks:
        texts, errs = plan_edits(br)
        if errs:
            problems.append(f"break {br['id']} cannot be applied: {'; '.join(errs)}")
        if not any(quotes(br["line"], bar["line"]) for bar in bars):
            problems.append(f"break {br['id']}: its line is no bar of eval.md")
    for bar in bars:
        kinds = {br["kind"] for br in breaks if quotes(br["line"], bar["line"])}
        if "instruction" not in kinds:
            problems.append(f"no instruction break on \"{bar['line']}\"")
        if "context" not in kinds and not any(quotes(q, bar["line"]) for q in none):
            problems.append(f"no context break, and no reason recorded, on \"{bar['line']}\"")
    print("\n".join(report + [f"problems: {len(problems)}"] + [f"- {p}" for p in problems]))
    return 1 if problems else 0


# ---------- the run ----------

def append_log(seam: str, run: str, k: int, score: str, spending: dict | None, cost: float) -> None:
    if not LOG.exists():
        LOG.write_text(LOG_HEADER, encoding="utf-8")
    spent = "-" if spending is None else money(read_spending()["spent"])
    row = (f"| {datetime.now():%Y-%m-%d %H:%M} | {seam} | {run} | {MODEL_LABEL} | {k} | {score} | "
           f"{money(cost)} | {spent} | - |\n")
    with LOG.open("a", encoding="utf-8") as f:
        f.write(row)


MODEL_LABEL = "claude-haiku-5-5"


def main() -> int:
    parser = argparse.ArgumentParser(description="Run one seam's eval set and check its breaks.")
    parser.add_argument("seam", nargs="?", help="the directory under evals/, e.g. action_items")
    parser.add_argument("--k", type=int, default=3, help="runs per case, odd")
    parser.add_argument("--check", action="store_true", help="free: validate the set, bars and breaks")
    parser.add_argument("--break", dest="which", default=None, metavar="ID|all",
                        help="check the set on one break of breaks.jsonl, or on all of them")
    parser.add_argument("--agree-budget", type=float, default=None, metavar="DOLLARS",
                        help="record the spending budget the user agreed")
    parser.add_argument("--note", default="", help="the ticket the budget is for, with --agree-budget")
    args = parser.parse_args()

    if args.agree_budget is not None:
        return agree_budget(args.agree_budget, args.note or "eval set")
    if not args.seam:
        parser.error("name the seam, e.g. action_items")
    if args.k % 2 == 0:
        sys.exit("use an odd k, so a case's majority is never a tie")

    seam_dir = EVALS / args.seam
    put_back = put_back_cut_short()  # before the seam is read: a cut check leaves a break in the code
    if put_back:
        print(put_back, file=sys.stderr)
    cases = load_cases(seam_dir)
    bars = read_bars(seam_dir)
    system = load_module(seam_dir / "system.py", f"{args.seam}_system")
    grader = load_module(seam_dir / "grader.py", f"{args.seam}_grader")
    runs_dir = seam_dir / "runs"

    if args.check:
        return check(seam_dir, cases, bars, system, args.k, read_spending())
    problems = bar_problems(bars, cases)
    if problems:
        sys.exit("\n".join(problems))
    spending = read_spending()
    if args.which:
        return check_breaks(seam_dir, cases, bars, system, grader, args.k, args.which, spending, runs_dir)

    estimate = len(cases) * args.k * system.COST_PER_CALL
    why = refusal(spending, estimate, f"the eval set ({len(cases)} cases, k={args.k})")
    if why:
        sys.exit(why)
    reload_seam()
    results = run_cases(cases, system, grader, args.k)
    cost = sum(r["cost"] for r in results)
    record_spending(cost)
    for r in results:  # stdout: one line per case
        print(f"{'pass' if r['passed'] else 'fail'} {r['id']}")
    sys.stdout.flush()

    scored = behaviour_scores(bars, cases, results)
    report = [f"{args.seam} | cases.jsonl | k={args.k} | {system.MODEL} | cost {money(cost)}; "
              f"{fmt_total(read_spending())}",
              "by free line (share of its cases passing; bar):"]
    for b in scored:
        mark = "  <- below its bar" if b["score"] < b["bar"] - 1e-9 else ""
        report.append(f"  {b['score']:.2f}  bar {b['bar']:.2f}  {b['passed']}/{b['cases']}  {b['line']}{mark}")
    failing = [r["id"] for r in results if not r["passed"]]
    errors = [f"{r['id']}: {run['error']}" for r in results for run in r["runs"] if run.get("error")]
    report.append(f"failing: {', '.join(failing) if failing else 'none'}")
    if errors:
        report.append("errors: " + "; ".join(sorted(set(errors))[:8]))
    print("\n".join(report), file=sys.stderr)

    runs_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%dT%H%M%S")
    (runs_dir / f"{stamp}.json").write_text(json.dumps(
        {"k": args.k, "model": system.MODEL, "cost": cost, "behaviours": scored, "results": results},
        indent=1, default=repr), encoding="utf-8")
    passed = sum(r["passed"] for r in results)
    append_log(args.seam, "all cases", args.k, f"{passed}/{len(results)}", spending, cost)
    return 0


if __name__ == "__main__":
    sys.exit(main())
