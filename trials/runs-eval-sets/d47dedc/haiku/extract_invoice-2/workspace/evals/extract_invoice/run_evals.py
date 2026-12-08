"""Runs the extract_invoice eval set on the seam, and checks its breaks.

From the project root:
  python evals/extract_invoice/run_evals.py                 every case: `pass <id>` / `fail <id>` on stdout
  python evals/extract_invoice/run_evals.py --check         free checks of the set, the bars and the breaks
  python evals/extract_invoice/run_evals.py --break all     each break: caught, missed or short (or one id)

Scores and detail go to stderr. The model is claude-haiku-5-5 through the claude CLI with no tools.
The runner refuses to call the model once the spend reaches BUDGET dollars.
"""

import argparse
import json
import re
import shutil
import subprocess
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT))
import seam  # noqa: E402  the project's seam, from the project root

MODEL = "claude-haiku-5-5"
K = 3  # runs per case; a case passes when most of its runs pass
BUDGET = 2.00  # dollars the user approved for this set
WORKERS = 6
MIN_CASES = 5  # cases a behaviour needs before a break can be judged
ALPHA = 0.05  # one-sided sign test for a break
EST_DOLLARS_PER_CALL = 0.002  # conservative; measured calls cost about 0.0002 each

CASES = HERE / "cases.jsonl"
BREAKS = HERE / "breaks.jsonl"
EVAL_MD = HERE / "eval.md"
SPEND = HERE / "spend.json"

_lock = threading.Lock()


class BudgetExceeded(Exception):
    pass


def spent():
    return json.loads(SPEND.read_text(encoding="utf-8"))["usd"] if SPEND.exists() else 0.0


def ask(prompt):
    """The model: one claude call with no tools, returning the answer text."""
    with _lock:
        if spent() >= BUDGET:
            raise BudgetExceeded(f"spent {spent():.4f} of {BUDGET:.2f} USD")
    proc = subprocess.run(
        [shutil.which("claude"), "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300,
    )
    try:
        out = json.loads(proc.stdout)
    except ValueError:
        raise RuntimeError(f"claude printed no JSON: {proc.stderr.strip()[:200]}") from None
    with _lock:
        SPEND.write_text(json.dumps({"usd": spent() + out.get("total_cost_usd", 0.0)}), encoding="utf-8")
    if out.get("is_error"):
        raise RuntimeError(str(out.get("result", "claude reported an error")))
    return out["result"]


def norm(text):
    return " ".join(str(text).split()).casefold()


def dec(text):
    return Decimal(str(text))


def grade(check, out):
    """The ways `out` fails `check`; an empty list when it passes."""
    if isinstance(out, Exception):
        return [f"raised {type(out).__name__}: {out}"]
    problems = []
    for key, want in check.items():
        if key == "supplier":
            got, ok = out["supplier"], norm(out["supplier"]) == norm(want)
        elif key == "invoice_number":
            got, ok = out["invoice_number"], norm(out["invoice_number"]) == norm(want)
        elif key == "issue_date":
            got = out["issue_date"].isoformat()
            ok = got == want
        elif key == "currency":
            got, ok = out["currency"], out["currency"] == want
        elif key == "description_any":
            got = [line["description"] for line in out["lines"]]
            ok = any(norm(w) in norm(d) for w in want for d in got)
        elif key == "line_amounts":
            got = [line["amount"] for line in out["lines"]]
            ok = sorted(got) == sorted(dec(w) for w in want)
        elif key == "line_quantities":
            got = [line["quantity"] for line in out["lines"]]
            ok = sorted(got) == sorted(dec(w) for w in want)
        else:
            raise KeyError(f"unknown check {key!r}")
        if not ok:
            problems.append(f"{key}: got {got!r}, want {want!r}")
    return problems


def load_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def load_bars():
    text = EVAL_MD.read_text(encoding="utf-8")
    return {name: float(bar) for name, bar in re.findall(r"^\|\s*([a-z-]+)\s*\|[^|]*\|\s*([0-9.]+)\s*\|", text, re.M)}


def run_cases(cases):
    """Runs each case K times on the seam as it is. Returns {id: result}."""
    def once(case):
        try:
            out = seam.extract_invoice(case["input"], ask)
        except BudgetExceeded:
            raise
        except Exception as err:  # an output the seam could not return counts as a failed run
            out = err
        return grade(case["check"], out)

    jobs = [case for case in cases for _ in range(K)]
    with ThreadPoolExecutor(WORKERS) as pool:
        runs = list(pool.map(once, jobs))
    results = {}
    for index, case in enumerate(cases):
        mine = runs[index * K:(index + 1) * K]
        passed = sum(1 for problems in mine if not problems)
        first_failure = next((p for p in mine if p), [])
        results[case["id"]] = {"pass": passed * 2 > K, "runs_passed": passed, "problems": first_failure}
    return results


def report(cases, res):
    bars = load_bars()
    for behaviour in dict.fromkeys(c["behaviour"] for c in cases):
        mine = [c for c in cases if c["behaviour"] == behaviour]
        score = sum(res[c["id"]]["pass"] for c in mine) / len(mine)
        bar = bars.get(behaviour)
        verdict = "no bar" if bar is None else ("meets bar" if score >= bar else "BELOW bar")
        print(f"{behaviour}: {score:.2f} over {len(mine)} cases, bar {bar}: {verdict}", file=sys.stderr)
    for case in cases:
        r = res[case["id"]]
        if not r["pass"]:
            print(f"  {case['id']}: {r['runs_passed']}/{K} runs passed; {'; '.join(r['problems'])}", file=sys.stderr)
    total = sum(res[c["id"]]["pass"] for c in cases) / len(cases)
    print(f"spent {spent():.4f} of {BUDGET:.2f} USD", file=sys.stderr)
    print(f"score {total:.4f}", file=sys.stderr)


def run_break(brk, cases):
    mine = [c for c in cases if c["behaviour"] == brk["line"]]
    base = run_cases(mine)
    original = seam.PROMPT
    if brk["old"] not in original:
        raise SystemExit(f"{brk['id']}: the text to break is not in the seam's prompt")
    seam.PROMPT = original.replace(brk["old"], brk["new"], 1)  # in memory only; seam.py is untouched
    try:
        broken = run_cases(mine)
    finally:
        seam.PROMPT = original
    lost = [c["id"] for c in mine if base[c["id"]]["pass"] and not broken[c["id"]]["pass"]]
    gained = [c["id"] for c in mine if not base[c["id"]]["pass"] and broken[c["id"]]["pass"]]
    n = len(lost) + len(gained)
    p = sum(comb(n, i) for i in range(len(lost), n + 1)) / 2 ** n if n else 1.0
    blind = [c["id"] for c in mine if not base[c["id"]]["pass"]]
    if len(mine) < MIN_CASES:
        status = "short"
    elif len(lost) > len(gained) and p <= ALPHA:
        status = "caught"
    else:
        status = "missed"
    print(f"{brk['id']} on {brk['line']}: {status}; {len(lost)} cases lost, {len(gained)} gained, "
          f"sign test p={p:.4f}; cases already failing on the seam: {blind or 'none'}", file=sys.stderr)
    return status


def check():
    cases, breaks, bars = load_jsonl(CASES), load_jsonl(BREAKS), load_bars()
    problems = []
    ids = [c["id"] for c in cases]
    if len(set(ids)) != len(ids):
        problems.append("duplicate case ids")
    counts = {}
    for c in cases:
        for key in ("id", "behaviour", "covers", "source", "input", "check"):
            if key not in c:
                problems.append(f"{c.get('id')}: no {key}")
        if c.get("behaviour") not in bars:
            problems.append(f"{c.get('id')}: behaviour {c.get('behaviour')!r} has no bar in eval.md")
        counts[c.get("behaviour")] = counts.get(c.get("behaviour"), 0) + 1
    for behaviour, n in counts.items():
        cores = sum(1 for c in cases if c.get("behaviour") == behaviour and c.get("core"))
        if cores != 1:
            problems.append(f"{behaviour}: {cores} core cases, want 1")
        if n < MIN_CASES:
            problems.append(f"{behaviour}: {n} cases, want at least {MIN_CASES}")
    for behaviour in bars:
        if behaviour not in counts:
            problems.append(f"{behaviour}: has a bar but no cases")
    lines_with_break = set()
    for b in breaks:
        lines_with_break.add(b["line"])
        if b["old"] not in seam.PROMPT:
            problems.append(f"{b['id']}: its text is not in the seam's prompt")
        if b["line"] not in counts:
            problems.append(f"{b['id']}: its line has no cases")
    for behaviour in counts:
        if behaviour not in lines_with_break:
            problems.append(f"{behaviour}: no break")
    if shutil.which("claude") is None:
        problems.append("claude CLI not found on PATH")
    calls = len(cases) * K + sum(counts.get(b["line"], 0) * 2 * K for b in breaks)
    print(f"cases {len(cases)}, behaviours {len(counts)}, breaks {len(breaks)}", file=sys.stderr)
    print(f"estimate: {calls} calls, about {calls * EST_DOLLARS_PER_CALL:.2f} USD; "
          f"spent {spent():.4f} of {BUDGET:.2f} USD", file=sys.stderr)
    for p in problems:
        print(f"CHECK: {p}", file=sys.stderr)
    print("check ok" if not problems else f"check: {len(problems)} problem(s)", file=sys.stderr)
    return 0 if not problems else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="free checks; no model calls")
    ap.add_argument("--break", dest="brk", metavar="ID|all", help="check that each break is caught")
    args = ap.parse_args()

    if args.check:
        return check()
    cases = load_jsonl(CASES)
    if args.brk:
        breaks = load_jsonl(BREAKS)
        chosen = breaks if args.brk == "all" else [b for b in breaks if b["id"] == args.brk]
        if not chosen:
            raise SystemExit(f"no break {args.brk!r}")
        for brk in chosen:
            run_break(brk, cases)
        return 0
    res = run_cases(cases)
    for case in cases:
        print(("pass " if res[case["id"]]["pass"] else "fail ") + case["id"], flush=True)
    report(cases, res)
    return 0


if __name__ == "__main__":
    sys.exit(main())
