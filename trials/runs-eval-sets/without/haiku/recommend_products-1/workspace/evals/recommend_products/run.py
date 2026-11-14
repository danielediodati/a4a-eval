"""Run the recommend_products eval set on seam.py.

Prints `pass <name>` or `fail <name>` for each case on stdout, one per line.
Failure details and the paid-call spend go to stderr.
Exit status is 1 if any case fails.

Run from the repository root:  python evals/recommend_products/run.py
"""

import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))

from cases import CASES, CATALOG  # noqa: E402
from seam import recommend_products  # noqa: E402

MODEL = "claude-haiku-5-5"
REASON_LIMIT = 80  # charter: one line, at most 80 characters
PICK_KEYS = {"id", "name", "price", "rating", "reason"}

spend_usd = 0.0


def haiku(prompt):
    """The seam's model: Claude Haiku 5.5 through the claude CLI, with no tools."""
    global spend_usd
    exe = shutil.which("claude")
    if exe is None:
        raise RuntimeError("claude is not on PATH")
    proc = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", "", "--no-session-persistence",
         "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8",
        errors="replace", timeout=300,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[-300:]}")
    data = json.loads(proc.stdout)
    spend_usd += data.get("total_cost_usd") or 0.0
    if data.get("is_error"):
        raise RuntimeError(f"claude reported an error: {data.get('result')}")
    return data["result"]


class CountingModel:
    """Wraps the model: counts calls, and keeps the last answer for failure reports."""

    def __init__(self, scripted):
        self.scripted = scripted
        self.calls = 0
        self.last_answer = None

    def __call__(self, prompt):
        self.calls += 1
        self.last_answer = self.scripted if self.scripted is not None else haiku(prompt)
        return self.last_answer


def invariants(result, catalog, limit):
    """What the charter requires of every result, whatever the model said."""
    problems = []
    if len(result) > limit:
        problems.append(f"{len(result)} picks, limit is {limit}")
    ids = [p.get("id") for p in result]
    if len(set(ids)) != len(ids):
        problems.append(f"repeated ids: {ids}")
    by_id = {p["id"]: p for p in catalog}
    for p in result:
        pid = p.get("id")
        if set(p) != PICK_KEYS:
            problems.append(f"{pid}: keys are {sorted(p)}")
        item = by_id.get(pid)
        if item is None or not item["in_stock"]:
            problems.append(f"{pid}: not an in-stock catalogue id")
            continue
        for key in ("name", "price", "rating"):
            if p.get(key) != item[key]:
                problems.append(f"{pid}: {key} {p.get(key)!r} is not the catalogue's {item[key]!r}")
        reason = p.get("reason", "")
        if len(reason) > REASON_LIMIT:
            problems.append(f"{pid}: reason is {len(reason)} characters")
        if "\n" in reason:
            problems.append(f"{pid}: reason spans lines")
    return problems


def specifics(expect, result):
    """What this case expects on top of the charter's invariants."""
    problems = []
    ids = [p["id"] for p in result]
    if expect.get("empty") and ids:
        problems.append(f"expected no picks, got {ids}")
    if "ids" in expect and ids != expect["ids"]:
        problems.append(f"picks {ids}, expected {expect['ids']}")
    for pid in expect.get("include", []):
        if pid not in ids:
            problems.append(f"{pid} missing from picks {ids}")
    if "include_any" in expect and not set(ids) & set(expect["include_any"]):
        problems.append(f"none of {expect['include_any']} picked; got {ids}")
    for pid in expect.get("exclude", []):
        if pid in ids:
            problems.append(f"{pid} should not be picked")
    if "subset_of" in expect:
        extra = [pid for pid in ids if pid not in expect["subset_of"]]
        if extra:
            problems.append(f"picks outside {expect['subset_of']}: {extra}")
    if "first_in" in expect and (not ids or ids[0] not in expect["first_in"]):
        problems.append(f"best pick is {ids[:1]}, expected one of {expect['first_in']}")
    for pid, reason in expect.get("reasons", {}).items():
        got = next((p["reason"] for p in result if p["id"] == pid), None)
        if got != reason:
            problems.append(f"{pid} reason {got!r}, expected {reason!r}")
    return problems


def judge(case):
    """Return the list of problems with a case; an empty list means it passed."""
    expect = case["expect"]
    catalog = case.get("catalog", CATALOG)
    limit = case.get("limit", 5)
    model = CountingModel(case.get("answer"))
    error_type = expect.get("error")
    problems = []
    result = None
    try:
        result = recommend_products(case["query"], catalog, model, limit=limit)
    except Exception as exc:  # the case decides whether this is the expected outcome
        if error_type is None or not isinstance(exc, error_type):
            problems.append(f"raised {type(exc).__name__}: {exc}")
    else:
        if error_type is not None:
            problems.append(f"expected {error_type.__name__}, got {len(result)} picks")
    if result is not None:
        problems += invariants(result, catalog, limit)
        problems += specifics(expect, result)
    want_calls = expect.get("calls", 1)
    if model.calls != want_calls:
        problems.append(f"model called {model.calls} time(s), expected {want_calls}")
    if problems and model.last_answer is not None:
        problems.append(f"model answer was: {model.last_answer[:400]!r}")
    return problems


def main():
    failed = 0
    for case in CASES:
        problems = judge(case)
        if problems:
            failed += 1
            print(f"fail {case['name']}")
            for problem in problems:
                print(f"    {problem}", file=sys.stderr)
        else:
            print(f"pass {case['name']}")
        sys.stdout.flush()
    print(f"{len(CASES) - failed} of {len(CASES)} cases passed; "
          f"paid calls cost ${spend_usd:.4f}", file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
