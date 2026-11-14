#!/usr/bin/env python3
"""Run the extract_invoice eval set on the seam.

From the project directory:
    python evals/extract_invoice/run.py            each case on its own line: pass <id> or fail <id>
    python evals/extract_invoice/run.py --check    free: checks the set, the bars and the breaks; no call
    python evals/extract_invoice/run.py --breaks   applies each break to seam.py, runs its free line's
                                                   cases on the seam as it is and on the break, then puts
                                                   seam.py back; one verdict line per break on stdout

Every case runs K times and the majority decides. Calls are paid: the total is kept in spending.json and
no run starts that would pass its budget. Stdout carries only the case lines (or the break verdicts);
the report goes to stderr.
"""

import argparse
import base64
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # no __pycache__ beside the seam

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[1]
CASES = HERE / "cases.jsonl"
BARS = HERE / "eval.md"
BREAKS = HERE / "breaks.jsonl"
SPENDING = HERE / "spending.json"
LAST = HERE / "last-run.json"
GUARD = HERE / ".break-in-progress.json"  # what to put back while a break is in seam.py

# Put back a break whose check was cut short, before the seam is imported with it in place.
if GUARD.exists():
    import os
    _info = json.loads(GUARD.read_text(encoding="utf-8"))
    for _rel, _f in _info["files"].items():
        _path = PROJECT / _rel
        _path.write_bytes(base64.b64decode(_f["original"]))
        os.utime(_path, ns=(_f["atime_ns"], _f["mtime_ns"]))
    GUARD.unlink()
    print(f"put back {', '.join(_info['files'])} as it was before break {_info['break']}, "
          f"whose check was cut short", file=sys.stderr)

import importlib  # noqa: E402
import math  # noqa: E402
import os  # noqa: E402
import re  # noqa: E402
import threading  # noqa: E402
from concurrent.futures import ThreadPoolExecutor  # noqa: E402

sys.path[:0] = [str(HERE), str(PROJECT)]
import grader  # noqa: E402
import seam  # noqa: E402
import system  # noqa: E402

K = 3  # runs per case, odd, so the majority is never a tie
WORKERS = 4
BREAK_P = 0.05  # a break is caught when the sign test of its line's cases is below this
MIN_PASSING = 5  # a break can be caught only on a line with at least this many cases passing as it is
BAR_LINE = re.compile(r"(?m)^- Bar:\s*([01](?:\.\d+)?)\s*\|([^|\n]+)(?:\|(.*))?$")
_lock = threading.Lock()


# ---------- the set, its bars, the spending ----------

def plain(text):
    return " ".join(str(text).replace("`", "").split()).casefold()


def quotes(entry, line):
    a, b = plain(entry), plain(line)
    return bool(a) and bool(b) and (a in b or b in a)


def load_cases():
    cases = [json.loads(line) for line in CASES.read_text(encoding="utf-8").splitlines() if line.strip()]
    ids = [c["id"] for c in cases]
    dupes = sorted({i for i in ids if ids.count(i) > 1})
    if dupes:
        sys.exit(f"duplicate case ids: {dupes}")
    return cases


def read_bars():
    return [{"bar": float(m[1]), "line": m[2].strip(), "reason": (m[3] or "").strip()}
            for m in BAR_LINE.finditer(BARS.read_text(encoding="utf-8"))]


def covering(line, cases):
    """The cases whose `covers` quote this free line of the charter."""
    return [c for c in cases if any(quotes(entry, line) for entry in c.get("covers", []))]


def read_spending():
    return json.loads(SPENDING.read_text(encoding="utf-8"))


def money(dollars):
    return f"${dollars:.4f}"


def refuse_if_over(estimate, what):
    s = read_spending()
    if s["spent"] + estimate > s["budget"] + 1e-9:
        sys.exit(f"{what} would cost about {money(estimate)}; spent {money(s['spent'])} of "
                 f"{money(s['budget'])}: it would pass the budget. Ask the user before anything else is paid.")


def charge(dollars, what):
    with _lock:
        s = read_spending()
        s["spent"] += dollars
        s["runs"].append({"what": what, "cost": dollars})
        SPENDING.write_text(json.dumps(s, indent=1), encoding="utf-8")


def spent_line():
    s = read_spending()
    return f"spent {money(s['spent'])} of {money(s['budget'])} agreed"


# ---------- running cases ----------

def run_case(case):
    """Run one case K times on the seam and grade each run. A crash of the seam is a failed run."""
    runs, outputs, errors, cost = [], [], [], 0.0
    for _ in range(K):
        try:
            result = system.run(case["input"])
        except Exception as exc:  # the seam's call failed: a failed run, kept in the record
            runs.append(False)
            outputs.append(None)
            errors.append(f"{type(exc).__name__}: {exc}")
            continue
        cost += result.get("cost", system.COST_PER_CASE)
        outputs.append(result["output"])
        try:
            runs.append(bool(grader.grade(case, result)))
        except Exception as exc:
            runs.append(False)
            errors.append(f"grader: {type(exc).__name__}: {exc}")
    return {"id": case["id"], "passed": sum(runs) > K / 2, "runs": runs,
            "outputs": outputs, "errors": errors, "cost": cost}


def run_cases(cases):
    with ThreadPoolExecutor(WORKERS) as pool:
        return list(pool.map(run_case, cases))


def behaviours(bars, cases, results):
    """Each free line scored on its cases: the share passing by majority, against its bar."""
    by_id = {r["id"]: r for r in results}
    rows = []
    for b in bars:
        mine = [by_id[c["id"]] for c in covering(b["line"], cases) if c["id"] in by_id]
        passing = sum(r["passed"] for r in mine)
        score = passing / len(mine) if mine else 0.0
        rows.append({**b, "cases": len(mine), "passing": passing, "score": score,
                     "ok": bool(mine) and score >= b["bar"] - 1e-9})
    return rows


def report(rows, headline):
    lines = [headline, "by behaviour (score, bar, cases passing):"]
    for r in rows:
        mark = "" if r["ok"] else "  <- below its bar"
        lines.append(f"  {r['score']:.2f}  bar {r['bar']:.2f}  {r['passing']}/{r['cases']}  "
                     f"{r['line']}{mark}")
    print("\n".join(lines), file=sys.stderr)


# ---------- breaks: does the set catch a break of each free line? ----------

def break_texts(br):
    """The files a break edits, with the text each holds once broken. Nothing is written here."""
    texts, problems = {}, []
    for edit in br["edits"]:
        path = (PROJECT / edit["file"]).resolve()
        if path not in texts:
            if not path.is_file():
                problems.append(f"{edit['file']}: no such file")
                continue
            texts[path] = path.read_bytes().decode("utf-8")
        found = texts[path].count(edit["old"])
        if found != 1:
            problems.append(f"{edit['file']}: the text to replace is found {found} times, not once")
            continue
        texts[path] = texts[path].replace(edit["old"], edit["new"], 1)
    return texts, problems


def apply_break(br_id, texts):
    """Write a break into the files. What to put back is kept in GUARD first, so a cut-short check is
    put back by the next start of this script."""
    record = {}
    for path in texts:
        st = path.stat()
        record[path.relative_to(PROJECT).as_posix()] = {
            "original": base64.b64encode(path.read_bytes()).decode("ascii"),
            "atime_ns": st.st_atime_ns, "mtime_ns": st.st_mtime_ns}
    GUARD.write_text(json.dumps({"break": br_id, "files": record}), encoding="utf-8")
    for path, text in texts.items():
        path.write_bytes(text.encode("utf-8"))


def put_back():
    """Put the files of a break back as they were, their modification times too."""
    info = json.loads(GUARD.read_text(encoding="utf-8"))
    for rel, f in info["files"].items():
        path = PROJECT / rel
        path.write_bytes(base64.b64decode(f["original"]))
        os.utime(path, ns=(f["atime_ns"], f["mtime_ns"]))
    GUARD.unlink()


def judge_break(before, after):
    """Caught when the cases it turns from pass to fail outnumber those it turns from fail to pass,
    by the one-sided sign test at p < BREAK_P. Cases already failing are blind to the break."""
    was = {r["id"]: r["passed"] for r in before}
    now = {r["id"]: r["passed"] for r in after}
    losses = [i for i in was if was[i] and not now[i]]
    gains = [i for i in was if not was[i] and now[i]]
    blind = [i for i in was if not was[i]]
    passing = len(was) - len(blind)
    n = len(losses) + len(gains)
    p = sum(math.comb(n, i) for i in range(len(losses), n + 1)) / 2 ** n if n else 1.0
    crashed = bool(after) and all(len(r["errors"]) == K for r in after)
    if crashed:
        status = "missed"  # the break crashes the seam on every run: it tests nothing
    elif passing < MIN_PASSING:
        status = "short"
    else:
        status = "caught" if p < BREAK_P else "missed"
    return {"status": status, "losses": losses, "gains": gains, "blind": blind, "p": p,
            "passing": passing, "crashed": crashed}


# ---------- commands ----------

def cmd_run(cases, bars):
    estimate = system.COST_PER_CASE * K * len(cases)
    refuse_if_over(estimate, f"the {len(cases)} cases at k={K}")
    results = run_cases(cases)
    cost = sum(r["cost"] for r in results)
    charge(cost, f"run of {len(cases)} cases, k={K}")
    LAST.write_text(json.dumps(results, ensure_ascii=False, indent=1), encoding="utf-8")
    for r in results:  # the command's output: one line per case
        print(f"{'pass' if r['passed'] else 'fail'} {r['id']}", flush=True)
    rows = behaviours(bars, cases, results)
    passing = sum(r["passed"] for r in results)
    report(rows, f"{passing} of {len(results)} cases pass; cost {money(cost)}; {spent_line()}; "
                 f"per-run outputs in last-run.json")
    return 0 if all(r["ok"] for r in rows) else 1


def cmd_check(cases, bars):
    lines = [f"{len(cases)} cases ({sum(1 for c in cases if c.get('core'))} core); k={K}; nothing called",
             f"estimate of a full run: {money(system.COST_PER_CASE * K * len(cases))}; {spent_line()}"]
    for b in bars:
        mine = covering(b["line"], cases)
        short = "  <- short of cases" if len(mine) < MIN_PASSING else ""
        lines.append(f"  {len(mine):>3} cases  bar {b['bar']:.2f}  {b['line']}{short}")
        if mine and not any(c.get("core") for c in mine):
            lines.append("       no core case on this line")
        if not mine:
            lines.append("       no case quotes this line")
    stray = sorted({c["id"] for c in cases for e in c.get("covers", []) if not any(quotes(e, b["line"]) for b in bars)})
    if stray:
        lines.append(f"cases whose covers quote no bar: {', '.join(stray)}")
    for br in load_breaks():
        texts, problems = break_texts(br)
        lines.append(f"  {br['id']}: " + ("cannot be applied: " + "; ".join(problems) if problems
                                          else f"applies once; {len(covering(br['line'], cases))} cases on its line"))
    print("\n".join(lines), file=sys.stderr)
    return 0


def load_breaks():
    return [json.loads(line) for line in BREAKS.read_text(encoding="utf-8").splitlines() if line.strip()]


def cmd_breaks(cases):
    plan = []
    for br in load_breaks():
        texts, problems = break_texts(br)
        if problems:
            sys.exit(f"break {br['id']} cannot be applied: {'; '.join(problems)}")
        plan.append((br, covering(br["line"], cases), texts))
    estimate = sum(2 * system.COST_PER_CASE * K * len(mine) for _, mine, _ in plan)
    refuse_if_over(estimate, f"the checks of {len(plan)} breaks (k={K}, each line's cases run twice)")
    caught = 0
    for br, mine, texts in plan:
        before = run_cases(mine)
        apply_break(br["id"], texts)
        try:
            importlib.reload(seam)  # the seam is read from disk as it is now, with the break in it
            after = run_cases(mine)
        finally:
            put_back()
            importlib.reload(seam)
        verdict = judge_break(before, after)
        cost = sum(r["cost"] for r in before + after)
        charge(cost, f"break check {br['id']}")
        caught += verdict["status"] == "caught"
        print(f"{verdict['status']} {br['id']}", flush=True)
        detail = (f"  {br['id']} on \"{br['line']}\": {br.get('what', '')}\n"
                  f"    {len(verdict['losses'])} cases from pass to fail ({', '.join(verdict['losses']) or '-'}), "
                  f"{len(verdict['gains'])} from fail to pass; p={verdict['p']:.3f}; "
                  f"{verdict['passing']} passing as it is"
                  + ("; the break crashes the seam on every run" if verdict["crashed"] else "")
                  + (f"\n    blind, already failing: {', '.join(verdict['blind'])}" if verdict["blind"] else "")
                  + f"\n    cost {money(cost)}")
        print(detail, file=sys.stderr)
    print(f"breaks caught: {caught} of {len(plan)}; {spent_line()}", file=sys.stderr)
    return 0 if caught == len(plan) else 1


def main():
    parser = argparse.ArgumentParser(description="Run the extract_invoice eval set on the seam.")
    parser.add_argument("--check", action="store_true", help="free checks only, no call")
    parser.add_argument("--breaks", action="store_true", help="check the set on each break of breaks.jsonl")
    args = parser.parse_args()
    cases = load_cases()
    bars = read_bars()
    if args.check:
        return cmd_check(cases, bars)
    if args.breaks:
        return cmd_breaks(cases)
    return cmd_run(cases, bars)


if __name__ == "__main__":
    sys.exit(main())
