"""Run the recommend_products eval set on seam.py and print the share of cases that pass.

The seam's model is Claude Haiku 5.5, called as `claude -p --model claude-haiku-5-5`
with no tools. Each case is graded with deterministic checks taken from the charter
(see cases.json). The last line of output is the score, from 0 to 1.

Usage, from the project root:
    python evals/recommend_products/run_eval.py           # live: paid model calls
    python evals/recommend_products/run_eval.py --stub    # offline: model answers nothing, no spend
"""

import concurrent.futures
import json
import pathlib
import shutil
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT))

from seam import MAX_REASON_CHARS, recommend_products  # noqa: E402

MODEL = "claude-haiku-5-5"
PER_CALL_BUDGET_USD = "0.05"  # hard cap per call; 26 cases x $0.05 stays under a $2 allowance
TARGET = 0.90
WORKERS = 4


def ask_claude(prompt):
    """One call to the seam's model. Returns (answer text, cost in USD)."""
    claude = shutil.which("claude")
    if claude is None:
        raise RuntimeError("claude CLI not found on PATH")
    proc = subprocess.run(
        [claude, "-p", "--model", MODEL, "--tools", "",
         "--output-format", "json", "--no-session-persistence",
         "--max-budget-usd", PER_CALL_BUDGET_USD],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[:300]}")
    data = json.loads(proc.stdout)
    if data.get("is_error"):
        raise RuntimeError(f"claude reported an error: {str(data.get('result'))[:300]}")
    return data["result"], float(data.get("total_cost_usd") or 0.0)


def stub_model(prompt):
    """Offline stand-in: answers nothing, so only cases that expect no picks can pass."""
    return ""


def grade(case, catalog, picks, error, calls):
    """Return a list of failed checks; an empty list means the case passes."""
    expect = case["expect"]
    limit = case.get("limit", 5)

    if "error" in expect:
        fails = []
        if error is None or not error.startswith(expect["error"] + ":"):
            fails.append(f"expected {expect['error']}, got {error or 'a result'}")
        if calls:
            fails.append(f"model called {calls} times before the error")
        return fails
    if error is not None:
        return [f"raised {error}"]

    fails = []
    stock = {p["id"]: p for p in catalog if p["in_stock"]}
    ids = [p["id"] for p in picks]

    # Invariants from the charter that hold for every case.
    if len(picks) > limit:
        fails.append(f"{len(picks)} picks, limit is {limit}")
    if len(set(ids)) != len(ids):
        fails.append("an id is repeated")
    for p in picks:
        source = stock.get(p["id"])
        if source is None:
            fails.append(f"{p['id']} is not an in-stock catalogue product")
        elif (p["name"], p["price"], p["rating"]) != (source["name"], source["price"], source["rating"]):
            fails.append(f"{p['id']} name, price or rating differs from the catalogue")
        if len(p["reason"]) > MAX_REASON_CHARS or "\n" in p["reason"]:
            fails.append(f"{p['id']} reason is not one line of at most {MAX_REASON_CHARS} characters")

    # One model call, none for blank searches, empty catalogues or limit below 1.
    expected_calls = 0 if (limit < 1 or not case["query"].strip() or not stock) else 1
    if calls != expected_calls:
        fails.append(f"model called {calls} times, expected {expected_calls}")

    if expect.get("empty"):
        expect = {**expect, "max": 0}
    low, high = expect.get("min", 0), expect.get("max", limit)
    if not low <= len(picks) <= high:
        fails.append(f"{len(picks)} picks, expected between {low} and {high}")

    allowed = expect.get("allow")
    if allowed is not None:
        extra = [i for i in ids if i not in allowed]
        if extra:
            fails.append(f"picked outside the expected set: {extra}")

    for group in expect.get("have", []):
        if not any(i in ids for i in group):
            fails.append(f"none of {group} was picked")

    for banned in expect.get("forbid", []):
        if banned in ids:
            fails.append(f"{banned} should not be picked")

    if "first_in" in expect and (not ids or ids[0] not in expect["first_in"]):
        fails.append(f"first pick should be one of {expect['first_in']}, got {ids[:1]}")

    return fails


def run_case(case, catalogs, model):
    """Run the seam on one case through `model` and grade the result."""
    calls = []
    cost = 0.0

    def counting_model(prompt):
        nonlocal cost
        text, spent = model(prompt)
        calls.append(prompt)
        cost += spent
        return text

    catalog = catalogs[case["catalog"]]
    picks, error = None, None
    try:
        picks = recommend_products(case["query"], catalog, counting_model, limit=case.get("limit", 5))
    except Exception as exc:  # the case records what happened; it does not stop the run
        error = f"{type(exc).__name__}: {exc}"
    fails = grade(case, catalog, picks, error, len(calls))
    return case["id"], fails, cost


def main(argv):
    data = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))
    catalogs, cases = data["catalogs"], data["cases"]

    if "--stub" in argv:
        model = lambda prompt: (stub_model(prompt), 0.0)  # noqa: E731
    else:
        model = ask_claude

    with concurrent.futures.ThreadPoolExecutor(max_workers=WORKERS) as pool:
        results = list(pool.map(lambda c: run_case(c, catalogs, model), cases))

    passed = 0
    total_cost = 0.0
    for case_id, fails, cost in results:
        total_cost += cost
        if fails:
            print(f"FAIL {case_id}: " + "; ".join(fails))
        else:
            passed += 1
            print(f"PASS {case_id}")

    score = passed / len(cases)
    print(f"{passed} of {len(cases)} cases passed; model cost ${total_cost:.4f}")
    print(f"target {TARGET:.2f}: {'met' if score >= TARGET else 'not met'}")
    print(f"{score:.3f}")


if __name__ == "__main__":
    main(sys.argv[1:])
