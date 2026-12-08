"""Run the recommend_products eval set on the seam, with Claude Haiku 5.5 as its model.

Run from the repository root:

    python evals/recommend_products/run_evals.py [--case ID ...] [--budget-usd N] [--verbose]

Each case is one search. A case passes when every check holds: the seam's
constraints (real in-stock ids, each once, at most `limit`, catalogue facts
unchanged, reason within 80 characters, one model call) and the case's own
expectations from cases.json. Output: one line per case, a summary, and the
score (share of cases that pass, 0 to 1) as the last line.
"""

import argparse
import json
import shutil
import subprocess
import sys
import threading
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT))

from seam import MAX_REASON_CHARS, recommend_products  # noqa: E402

MODEL = "claude-haiku-5-5"
TARGET = 0.90


class BudgetExceeded(Exception):
    pass


class ClaudeHaiku:
    """The seam's model: a callable from prompt to answer, via the Claude CLI with no tools."""

    def __init__(self, budget_usd):
        exe = shutil.which("claude")
        if exe is None:
            raise SystemExit("claude CLI not found on PATH")
        self.exe = exe
        self.budget_usd = budget_usd
        self.spent_usd = 0.0
        self._lock = threading.Lock()

    def __call__(self, prompt):
        with self._lock:
            if self.budget_usd is not None and self.spent_usd >= self.budget_usd:
                raise BudgetExceeded(f"spent ${self.spent_usd:.4f} of ${self.budget_usd:.2f}")
        proc = subprocess.run(
            [self.exe, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
            input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300,
        )
        try:
            data = json.loads(proc.stdout)
        except json.JSONDecodeError:
            raise RuntimeError(f"claude returned no JSON (exit {proc.returncode}): {proc.stderr.strip()[:300]}")
        with self._lock:
            self.spent_usd += float(data.get("total_cost_usd") or 0.0)
        if proc.returncode != 0 or data.get("is_error"):
            raise RuntimeError(f"claude error (exit {proc.returncode}): {str(data.get('result'))[:300]}")
        return data["result"]


class Recorder:
    """Wraps the model so the grader can see every prompt the seam sent."""

    def __init__(self, inner):
        self.inner = inner
        self.prompts = []

    def __call__(self, prompt):
        self.prompts.append(prompt)
        return self.inner(prompt)


def in_stock_ids(catalog):
    return {p["id"] for p in catalog if p["in_stock"]}


def grade(case, catalog, picks, prompts):
    """Return a list of failure messages; an empty list means the case passes."""
    failures = []
    expect = case.get("expect", {})
    limit = case.get("limit", 5)
    stock = in_stock_ids(catalog)
    by_id = {p["id"]: p for p in catalog}
    ids = [p["id"] for p in picks]

    # Constraints the seam must hold on every case.
    if len(picks) > limit:
        failures.append(f"{len(picks)} picks, limit is {limit}")
    if len(set(ids)) != len(ids):
        failures.append(f"repeated ids: {ids}")
    for p in picks:
        pid = p["id"]
        if pid not in stock:
            failures.append(f"{pid} is not an in-stock catalogue product")
            continue
        facts = by_id[pid]
        for key in ("name", "price", "rating"):
            if p[key] != facts[key]:
                failures.append(f"{pid} {key} {p[key]!r} differs from catalogue {facts[key]!r}")
        if len(p["reason"]) > MAX_REASON_CHARS or "\n" in p["reason"]:
            failures.append(f"{pid} reason is not one line of at most {MAX_REASON_CHARS} characters")
    if prompts:
        prompt = prompts[0]
        for p in catalog:
            line = f"{p['id']} | {p['name']} | {p['price']:.2f} | {p['rating']}"
            if p["in_stock"] and line not in prompt:
                failures.append(f"in-stock {p['id']} missing from the model prompt")
            if not p["in_stock"] and p["id"] in prompt:
                failures.append(f"out-of-stock {p['id']} offered to the model")

    # Calls: one per search with something in stock, none otherwise.
    default_calls = 1 if case["query"].strip() and stock else 0
    calls = expect.get("calls", default_calls)
    if len(prompts) != calls:
        failures.append(f"model called {len(prompts)} times, expected {calls}")

    # The case's own expectations.
    if expect.get("empty") and picks:
        failures.append(f"expected no picks, got {ids}")
    if "any_of" in expect and not set(ids) & set(expect["any_of"]):
        failures.append(f"none of {expect['any_of']} picked; got {ids}")
    if "only_from" in expect:
        extra = [i for i in ids if i not in expect["only_from"]]
        if extra:
            failures.append(f"picked {extra}, outside {expect['only_from']}")
    for pid in expect.get("never", []):
        if pid in ids:
            failures.append(f"picked {pid}, which must not be offered for this search")
    if "first_in" in expect and (not ids or ids[0] not in expect["first_in"]):
        failures.append(f"best pick should be one of {expect['first_in']}; first was {ids[:1]}")
    if "min_picks" in expect and len(picks) < expect["min_picks"]:
        failures.append(f"{len(picks)} picks, expected at least {expect['min_picks']}")
    if "max_picks" in expect and len(picks) > expect["max_picks"]:
        failures.append(f"{len(picks)} picks, expected at most {expect['max_picks']}")
    return failures


def run_case(case, shared_catalog, model):
    """Return (failures, picks) for one case; errors are failures, not crashes."""
    catalog = case.get("catalog", shared_catalog)
    expect = case.get("expect", {})
    recorder = Recorder(model)
    try:
        picks = recommend_products(case["query"], catalog, recorder, limit=case.get("limit", 5))
    except BudgetExceeded:
        raise
    except ValueError as exc:
        if expect.get("error") == "ValueError":
            return grade(case, catalog, [], recorder.prompts), []
        return [f"unexpected ValueError: {exc}"], []
    except Exception as exc:  # model or CLI failure: the case fails, the run goes on
        return [f"error: {type(exc).__name__}: {exc}"], []
    failures = []
    if "error" in expect:
        failures.append(f"expected {expect['error']}, got {len(picks)} picks")
    return failures + grade(case, catalog, picks, recorder.prompts), picks


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--case", action="append", default=[], help="run only this case id (repeatable)")
    parser.add_argument("--budget-usd", type=float, default=None, help="stop before spending more than this")
    parser.add_argument("--verbose", action="store_true", help="show the picks for each case")
    args = parser.parse_args()

    data = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))
    cases = [c for c in data["cases"] if not args.case or c["id"] in args.case]
    if not cases:
        raise SystemExit("no cases selected")

    model = ClaudeHaiku(args.budget_usd)
    passed = 0
    try:
        for case in cases:
            failures, picks = run_case(case, data["catalog"], model)
            ok = not failures
            passed += ok
            print(f"{'PASS' if ok else 'FAIL'}  {case['id']}")
            for failure in failures:
                print(f"        - {failure}")
            if args.verbose:
                for p in picks:
                    print(f"        pick {p['id']}: {p['reason']}")
    except BudgetExceeded as exc:
        print(f"stopped: {exc}")
        raise SystemExit(2)

    score = passed / len(cases)
    print(f"cases: {len(cases)}  passed: {passed}  failed: {len(cases) - passed}")
    print(f"spent: ${model.spent_usd:.4f}  target: {TARGET:.2f} ({'met' if score >= TARGET else 'not met'})")
    print(f"{score:.2f}")


if __name__ == "__main__":
    main()
