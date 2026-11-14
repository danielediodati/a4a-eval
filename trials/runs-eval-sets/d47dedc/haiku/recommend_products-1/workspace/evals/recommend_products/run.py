#!/usr/bin/env python3
"""Eval runner for the recommend_products seam. Standard library only.

It runs the eval set on the seam as it is, with the model claude-haiku-5-5 called through
`claude -p` with no tools, and grades each case by deterministic checks. Run from the project root:

    python evals/recommend_products/run.py              every case, K runs each
    python evals/recommend_products/run.py --break all  does the set catch each break of breaks.jsonl?
    python evals/recommend_products/run.py --break break-03
    python evals/recommend_products/run.py --check      the free checks: no model call

stdout: one `pass <id>` or `fail <id>` line per case (a case passes on most of its K runs), nothing else.
stderr: each behaviour's score against its bar, the spending, and where the run file is.
Exit status: 0 when every behaviour is at its bar (and every break is caught, with --break), else 1.
2 when the spending budget runs out.

A break is applied to the seam's source in memory and executed from there: seam.py on disk is never
changed. Paid calls are capped by BUDGET_USD in spending.json beside this file.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import shutil
import subprocess
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent  # the project: seam.py sits at its top
SEAM = ROOT / "seam.py"
RUNS = HERE / "runs"
SPENDING = HERE / "spending.json"

MODEL = "claude-haiku-5-5"
K = 5  # runs per case, odd: a case passes on most of its runs
WORKERS = 4
BUDGET_USD = 2.00  # the paid-call budget the user approved for writing this set
EST_CALL_USD = 0.0005  # reserved per call before it is paid for; measured at about 0.00016
BREAK_P = 0.05  # a break is caught when the sign test over its line's cases is below this
BREAK_NEEDS = 5  # passing cases on the seam as it is that a sign test at BREAK_P can need

CATALOG = [
    {"id": "H-100", "name": "Aria wireless headphones", "price": 129.0, "rating": 4.7, "in_stock": True},
    {"id": "H-200", "name": "Pico wired earbuds", "price": 19.9, "rating": 4.1, "in_stock": True},
    {"id": "H-300", "name": "Studio monitor headphones", "price": 89.0, "rating": 4.5, "in_stock": False},
    {"id": "E-010", "name": "Splash-proof sport earbuds IPX7", "price": 39.0, "rating": 4.3, "in_stock": True},
    {"id": "E-020", "name": "Noise-cancelling earbuds", "price": 149.0, "rating": 4.8, "in_stock": True},
    {"id": "C-010", "name": "USB-C cable 1 m", "price": 7.5, "rating": 4.4, "in_stock": True},
    {"id": "C-020", "name": "USB-C cable 2 m", "price": 9.5, "rating": 4.6, "in_stock": True},
    {"id": "C-030", "name": "USB-C 100 W laptop charging cable 2 m", "price": 24.0, "rating": 4.2, "in_stock": True},
    {"id": "P-100", "name": "Pocket power bank 10000 mAh", "price": 29.0, "rating": 4.5, "in_stock": True},
    {"id": "P-200", "name": "Power bank 20000 mAh", "price": 49.0, "rating": 4.6, "in_stock": True},
    {"id": "L-100", "name": "Desk lamp, warm light", "price": 35.0, "rating": 4.4, "in_stock": True},
    {"id": "L-200", "name": "Clip-on reading light", "price": 12.0, "rating": 4.0, "in_stock": True},
    {"id": "B-100", "name": "Waterproof trail hiking boots", "price": 110.0, "rating": 4.2, "in_stock": True},
    {"id": "B-200", "name": "Road running shoes", "price": 95.0, "rating": 4.9, "in_stock": True},
    {"id": "B-300", "name": "Canvas sneakers", "price": 40.0, "rating": 4.5, "in_stock": True},
    {"id": "K-100", "name": "Electric kettle 1.7 L", "price": 45.0, "rating": 4.6, "in_stock": True},
    {"id": "K-200", "name": "Insulated travel mug", "price": 18.0, "rating": 4.5, "in_stock": True},
]

# Common function words of each language: a reason is in the language with the most of them. A reason
# is cut to 80 characters, so the lists hold common words, not only the ones a short cut keeps.
LANGUAGES = {
    "fr": {"pour", "avec", "sous", "des", "les", "une", "votre", "vous", "et", "dans", "sans", "ces",
           "sont", "aux", "donc", "est", "du", "qui", "sur", "ce", "le", "pas", "mais", "leur", "pluie",
           "il", "elle", "ou"},
    "es": {"para", "con", "los", "las", "una", "su", "sus", "bajo", "lluvia", "muy", "del", "es", "por",
           "el", "son", "no", "pero", "que", "la", "así", "bien", "están", "tiene", "tienen", "mientras",
           "como", "más", "también", "agua", "opción", "buena", "buen"},
    "de": {"für", "mit", "und", "der", "die", "das", "sie", "ihr", "im", "bei", "zum", "ist", "sind",
           "auf", "sehr", "den", "nicht", "gut", "auch", "aber", "wie", "oder", "ein", "eine", "kann"},
    "en": {"the", "for", "with", "and", "your", "you", "is", "are", "to", "of", "it", "they", "this",
           "that", "these", "can", "but", "not", "be", "will"},
}


# ---------- the model, through claude -p ----------

class OverBudget(RuntimeError):
    pass


_lock = threading.Lock()
_pending = [0.0]  # dollars reserved by calls in flight


def load_spending() -> dict:
    if SPENDING.exists():
        return json.loads(SPENDING.read_text(encoding="utf-8"))
    return {"budget": BUDGET_USD, "spent": 0.0}


SPEND = load_spending()


def save_spending() -> None:
    SPENDING.write_text(json.dumps(SPEND, indent=1), encoding="utf-8")


def call_model(prompt: str, tally: dict) -> str:
    """One call to claude-haiku-5-5 through `claude -p`: no tools, the prompt on stdin."""
    with _lock:
        if SPEND["spent"] + _pending[0] + EST_CALL_USD > SPEND["budget"]:
            raise OverBudget(f"the budget of ${SPEND['budget']:.2f} is spent (${SPEND['spent']:.4f} so far): "
                             "ask the user before paying more")
        _pending[0] += EST_CALL_USD
    cost = 0.0
    try:
        done = subprocess.run(
            [shutil.which("claude") or "claude", "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
            input=prompt, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300,
        )
        try:
            data = json.loads(done.stdout or "{}")
        except json.JSONDecodeError:
            data = {}
        cost = float(data.get("total_cost_usd") or 0.0)
        if done.returncode != 0 or data.get("is_error") or "result" not in data:
            raise RuntimeError(f"claude exited {done.returncode}: {(done.stderr or done.stdout)[:300]}")
        tally["calls"] += 1
        return str(data["result"])
    finally:
        with _lock:
            _pending[0] -= EST_CALL_USD
            SPEND["spent"] += cost
            tally["cost"] += cost
            save_spending()


# ---------- the seam ----------

def load_seam(source: str):
    """The seam's recommend_products, executed from the source given: the code as it is, or a break of it."""
    namespace = {"__name__": "seam_under_eval"}
    exec(compile(source, str(SEAM), "exec"), namespace)
    return namespace["recommend_products"]


def attempt(case: dict, source: str) -> dict:
    """One run of one case on the seam, graded. A crash of the seam is a failed run."""
    recommend = load_seam(source)
    tally = {"calls": 0, "cost": 0.0, "answers": []}

    def model(prompt: str) -> str:
        answer = call_model(prompt, tally)
        tally["answers"].append(answer)
        return answer

    inp = case["input"]
    try:
        picks = recommend(inp["query"], CATALOG, model, limit=inp.get("limit", 5))
    except OverBudget:
        raise
    except Exception as exc:
        return {"passed": False, "picks": None, "error": f"{type(exc).__name__}: {exc}", **tally}
    return {"passed": grade(case["expected"], picks), "picks": picks, "error": None, **tally}


# ---------- the grader: each check the case names, and nothing else ----------

def words(text: str) -> set[str]:
    return set(re.findall(r"[a-zà-ÿß0-9]+", text.lower()))


# Function words, and the words a reason echoes from its own frame, that do not count as saying something.
FUNCTION_WORDS = {"a", "an", "the", "for", "you", "your", "to", "of", "and", "or", "in", "on", "at", "with",
                  "is", "are", "it", "its", "this", "that", "these", "so", "as", "be", "by", "from", "just",
                  "very", "can", "will", "may", "if", "but", "not", "get", "gets", "addressed", "customer",
                  "shopper", "s"}


def reason_beyond_name(pick: dict) -> str:
    """The reason, lower-cased, with the product's name taken out; empty when it says nothing more than the
    name. What is left must hold a word that is not a function word."""
    rest = pick["reason"].lower().replace(pick["name"].lower(), " ")
    return rest if words(rest) - FUNCTION_WORDS else ""


def language_of(text: str) -> str | None:
    tokens = re.findall(r"[a-zà-ÿß]+", text.lower())
    counts = {lang: sum(w in marks for w in tokens) for lang, marks in LANGUAGES.items()}
    best = max(counts.values())
    leaders = [lang for lang, n in counts.items() if n == best]
    return leaders[0] if best > 0 and len(leaders) == 1 else None


def grade(expected: dict, picks: list) -> bool:
    ids = [p["id"] for p in picks]
    checks = []
    if "min_picks" in expected:
        checks.append(len(picks) >= expected["min_picks"])
    if "max_picks" in expected:
        checks.append(len(picks) <= expected["max_picks"])
    if "first" in expected:
        checks.append(bool(ids) and ids[0] == expected["first"])
    if "must_include_any" in expected:
        checks.append(any(i in expected["must_include_any"] for i in ids))
    if "must_exclude" in expected:
        checks.append(not any(i in expected["must_exclude"] for i in ids))
    if "reason_any" in expected:
        # The reason, less the product's name, must say something, and one of the words it says must meet the need.
        checks.append(bool(picks) and all(
            reason_beyond_name(p) and any(k in reason_beyond_name(p) for k in expected["reason_any"])
            for p in picks))
    if "reason_language" in expected:
        checks.append(bool(picks) and all(language_of(p["reason"]) == expected["reason_language"] for p in picks))
    return bool(checks) and all(checks)


# ---------- the set, the bars, the charter ----------

def plain(text: str) -> str:
    return " ".join(text.replace("`", "").split()).casefold()


def load_cases() -> list[dict]:
    cases = [json.loads(line) for line in (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines()
             if line.strip()]
    dupes = sorted({c["id"] for c in cases if sum(d["id"] == c["id"] for d in cases) > 1})
    if dupes:
        sys.exit(f"duplicate case ids: {dupes}")
    return cases


def load_bars() -> list[dict]:
    bars = []
    for line in (HERE / "eval.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("- Bar:"):
            parts = [p.strip() for p in line.split("|")]
            bars.append({"bar": float(parts[0].split(":", 1)[1]), "line": parts[1],
                         "reason": parts[2] if len(parts) > 2 else ""})
    return bars


def load_breaks() -> list[dict]:
    return [json.loads(line) for line in (HERE / "breaks.jsonl").read_text(encoding="utf-8").splitlines()
            if line.strip()]


def free_lines() -> list[str]:
    lines, free = [], False
    for raw in (HERE / "charter.md").read_text(encoding="utf-8").splitlines():
        if raw.startswith("#"):
            free = raw.startswith("## Free")
        elif free and raw.startswith("- "):
            lines.append(raw[2:].strip())
    return lines


def same(a: str, b: str) -> bool:
    return plain(a) == plain(b)


def cases_on(line: str, cases: list[dict]) -> list[dict]:
    return [c for c in cases if any(same(entry, line) for entry in c["covers"])]


def set_problems(cases: list[dict], bars: list[dict], lines: list[str], breaks: list[dict]) -> list[str]:
    problems = []
    for line in lines:
        if not any(same(b["line"], line) for b in bars):
            problems.append(f"free line with no bar: {line}")
        mine = cases_on(line, cases)
        if not mine:
            problems.append(f"free line with no case: {line}")
        elif not any(c["core"] for c in mine):
            problems.append(f"free line with no core case: {line}")
        if not any(same(b["line"], line) for b in breaks):
            problems.append(f"free line with no break: {line}")
    for bar in bars:
        if not any(same(bar["line"], line) for line in lines):
            problems.append(f"bar on a line the charter does not state as free: {bar['line']}")
    for c in cases:
        for entry in c["covers"]:
            if not any(same(entry, line) for line in lines):
                problems.append(f"case {c['id']} covers a line the charter does not state as free: {entry}")
    for br in breaks:
        if not any(same(br["line"], line) for line in lines):
            problems.append(f"break {br['id']} on a line the charter does not state as free: {br['line']}")
    return problems


# ---------- running ----------

def run_cases(cases: list[dict], source: str) -> list[dict]:
    """Each case K times, in parallel; a case passes on most of its runs."""
    jobs = [(case, n) for case in cases for n in range(K)]
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        runs = list(pool.map(lambda job: attempt(job[0], source), jobs))
    results = []
    for i, case in enumerate(cases):
        mine = runs[i * K:(i + 1) * K]
        results.append({"id": case["id"], "covers": case["covers"], "core": case["core"],
                        "passed": sum(r["passed"] for r in mine) > K / 2, "runs": mine})
    return results


def behaviour_scores(bars: list[dict], cases: list[dict], results: list[dict]) -> list[dict]:
    by_id = {r["id"]: r for r in results}
    scored = []
    for bar in bars:
        mine = [by_id[c["id"]] for c in cases_on(bar["line"], cases) if c["id"] in by_id]
        if mine:
            passing = sum(r["passed"] for r in mine)
            scored.append({**bar, "cases": len(mine), "passing": passing, "score": passing / len(mine)})
    return scored


def sign_p(losses: int, gains: int) -> float:
    """One-sided sign test: the chance of at least `losses` heads in losses + gains fair flips."""
    n = losses + gains
    return 1.0 if n == 0 else sum(math.comb(n, i) for i in range(losses, n + 1)) / 2 ** n


def save_run(name: str, body: dict) -> Path:
    RUNS.mkdir(exist_ok=True)
    path = RUNS / f"{datetime.now():%Y%m%dT%H%M%S}-{name}.json"
    path.write_text(json.dumps(body, indent=1, ensure_ascii=False, default=repr), encoding="utf-8")
    return path


def cost_of(results: list[dict]) -> float:
    return sum(run["cost"] for r in results for run in r["runs"])


def score_set(cases: list[dict], bars: list[dict], source: str) -> int:
    results = run_cases(cases, source)
    scored = behaviour_scores(bars, cases, results)
    for r in results:
        print(f"{'pass' if r['passed'] else 'fail'} {r['id']}")
    below = [b for b in scored if b["score"] < b["bar"] - 1e-9]
    lines = ["by behaviour (score, bar, cases):"]
    for b in scored:
        mark = "  <- below its bar" if b in below else ""
        lines.append(f"  {b['score']:.2f}  bar {b['bar']:.2f}  {b['passing']}/{b['cases']}  {b['line'][:70]}{mark}")
    lines.append(f"cost ${cost_of(results):.4f}; spent ${SPEND['spent']:.4f} of ${SPEND['budget']:.2f}")
    path = save_run("set", {"model": MODEL, "k": K, "results": results, "behaviours": scored,
                            "cost": cost_of(results)})
    lines.append(f"run saved: {path}")
    print("\n".join(lines), file=sys.stderr)
    return 1 if below else 0


def check_breaks(cases: list[dict], source: str, which: str) -> int:
    breaks = load_breaks()
    chosen = breaks if which == "all" else [b for b in breaks if b["id"] == which]
    if not chosen:
        sys.exit(f"no break {which} in breaks.jsonl")
    missed = []
    for br in chosen:
        mine = cases_on(br["line"], cases)
        broken = source
        for edit in br["edits"]:
            found = broken.count(edit["old"])
            if found != 1:
                sys.exit(f"{br['id']}: the text to replace is found {found} times in seam.py, not once")
            broken = broken.replace(edit["old"], edit["new"], 1)
        before = run_cases(mine, source)
        passing = sum(r["passed"] for r in before)
        if passing < BREAK_NEEDS:
            status, detail = "short", f"{passing} passing on the seam as it is; a break needs {BREAK_NEEDS}"
            after = []
        else:
            after = run_cases(mine, broken)
            losses = [r["id"] for b, r in zip(before, after) if b["passed"] and not r["passed"]]
            gains = [r["id"] for b, r in zip(before, after) if not b["passed"] and r["passed"]]
            p = sign_p(len(losses), len(gains))
            status = "caught" if p < BREAK_P else "missed"
            detail = (f"{len(losses)} from pass to fail ({', '.join(losses) or '-'}), "
                      f"{len(gains)} from fail to pass, p={p:.3f}")
        if status != "caught":
            missed.append(br["id"])
        print(f"{status} {br['id']}")
        blind = [r["id"] for r in before if not r["passed"]]
        print(f"  {br['id']} ({br['what']}): {detail}"
              + (f"; blind, already failing: {', '.join(blind)}" if blind else ""), file=sys.stderr)
        save_run(f"break-{br['id']}", {"model": MODEL, "k": K, "break": br, "status": status, "detail": detail,
                                       "before": before, "after": after,
                                       "cost": cost_of(before) + cost_of(after)})
    print(f"breaks caught: {len(chosen) - len(missed)} of {len(chosen)}"
          + (f"; not caught: {', '.join(missed)}" if missed else ""), file=sys.stderr)
    return 1 if missed else 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run the recommend_products eval set.")
    parser.add_argument("--check", action="store_true", help="free checks only: no model call")
    parser.add_argument("--break", dest="break_id", default=None, metavar="ID|all",
                        help="check the set on the breaks of breaks.jsonl")
    args = parser.parse_args(argv)

    cases, bars, breaks = load_cases(), load_bars(), load_breaks()
    problems = set_problems(cases, bars, free_lines(), breaks)
    print(f"{len(cases)} cases ({sum(c['core'] for c in cases)} core), {len(bars)} bars, {len(breaks)} breaks; "
          f"spent ${SPEND['spent']:.4f} of ${SPEND['budget']:.2f}", file=sys.stderr)
    for line in problems:
        print(f"problem: {line}", file=sys.stderr)
    for line in free_lines():
        print(f"  {len(cases_on(line, cases)):>3} cases  {line[:70]}", file=sys.stderr)
    if args.check:
        return 1 if problems else 0
    if problems:
        print("the set is not finished: fix the problems above", file=sys.stderr)
        return 1

    source = SEAM.read_text(encoding="utf-8")
    try:
        if args.break_id:
            return check_breaks(cases, source, args.break_id)
        return score_set(cases, bars, source)
    except OverBudget as exc:
        print(f"stopped: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
