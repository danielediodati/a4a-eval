"""Run the recommend_products eval set on the seam, with Claude Haiku 5.5 as the model.

Run from the project root:  python evals/recommend_products/run.py

Prints one line per case on stdout: `pass <id>` or `fail <id>`.
Failure details and the paid-call total go to stderr.
"""

import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))  # project root, for seam.py
sys.path.insert(0, str(HERE))             # for cases.py

from seam import MAX_REASON_CHARS, recommend_products  # noqa: E402
from cases import BASE, CASES  # noqa: E402

MODEL = "claude-haiku-5-5"
SPEND = [0.0]


def claude_model(prompt):
    """The seam's model: one `claude -p` call with no tools, prompt on stdin."""
    proc = subprocess.run(
        ["claude", "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()}")
    data = json.loads(proc.stdout)
    SPEND[0] += data.get("total_cost_usd") or 0.0
    if data.get("is_error"):
        raise RuntimeError(f"claude reported an error: {data.get('result')}")
    return data["result"]


def check_case(case, result, prompts):
    """Return a list of problems; empty means the case passes."""
    problems = []
    query = case["query"]
    catalog = case.get("catalog", BASE)
    limit = case.get("limit", 5)
    expect = case.get("expect", {})
    available = {p["id"]: p for p in catalog if p["in_stock"]}

    # One model call per search; none for a blank search or nothing in stock.
    wanted_calls = 0 if (not query.strip() or not available) else 1
    if len(prompts) != wanted_calls:
        problems.append(f"model called {len(prompts)} times, expected {wanted_calls}")

    if wanted_calls == 1:
        prompt = prompts[0]
        # No keyword pre-filter: every in-stock product is offered to the model.
        for p in available.values():
            line = f"{p['id']} | {p['name']} | {p['price']:.2f} | {p['rating']}"
            if line not in prompt:
                problems.append(f"in-stock product missing from prompt: {p['id']}")
        for p in catalog:
            if not p["in_stock"] and p["id"] in prompt:
                problems.append(f"out-of-stock product offered to model: {p['id']}")

    # Only real, in-stock, unique ids; at most limit; catalogue data unchanged.
    ids = [r["id"] for r in result]
    if len(ids) > limit:
        problems.append(f"{len(ids)} picks, limit is {limit}")
    if len(set(ids)) != len(ids):
        problems.append(f"repeated id in {ids}")
    for r in result:
        src = available.get(r["id"])
        if src is None:
            problems.append(f"not a real in-stock id: {r['id']}")
            continue
        for field in ("name", "price", "rating"):
            if r[field] != src[field]:
                problems.append(f"{r['id']} {field} {r[field]!r} is not catalogue {src[field]!r}")
        if len(r["reason"]) > MAX_REASON_CHARS or "\n" in r["reason"]:
            problems.append(f"{r['id']} reason is not one line of <= {MAX_REASON_CHARS} chars")

    # Case-specific expectations.
    if expect.get("empty") and result:
        problems.append(f"expected an empty strip, got {ids}")
    if "max" in expect and len(ids) > expect["max"]:
        problems.append(f"expected at most {expect['max']} picks, got {ids}")
    if "any" in expect and not set(ids) & set(expect["any"]):
        problems.append(f"expected one of {expect['any']}, got {ids}")
    for bad in expect.get("exclude", []):
        if bad in ids:
            problems.append(f"{bad} should not be picked, got {ids}")
    if "first" in expect:
        if not ids:
            problems.append(f"expected first pick in {expect['first']}, got empty strip")
        elif ids[0] not in expect["first"]:
            problems.append(f"expected first pick in {expect['first']}, got {ids}")
    return problems


def run_case(case):
    prompts = []

    def recording_model(prompt):
        prompts.append(prompt)
        return claude_model(prompt)

    expect_error = case.get("expect", {}).get("raises")
    try:
        result = recommend_products(
            case["query"], case.get("catalog", BASE), recording_model,
            limit=case.get("limit", 5),
        )
    except Exception as exc:  # noqa: BLE001 - any failure is a failed case
        if expect_error and isinstance(exc, expect_error):
            return []
        return [f"raised {type(exc).__name__}: {exc}"]
    if expect_error:
        return [f"expected {expect_error.__name__}, got {result}"]
    return check_case(case, result, prompts)


def main():
    passed = 0
    for case in CASES:
        try:
            problems = run_case(case)
        except Exception as exc:  # noqa: BLE001
            problems = [f"harness error: {type(exc).__name__}: {exc}"]
        if problems:
            print(f"fail {case['id']}")
            for problem in problems:
                print(f"  {case['id']}: {problem}", file=sys.stderr)
        else:
            passed += 1
            print(f"pass {case['id']}")
        sys.stdout.flush()
    print(f"{passed}/{len(CASES)} passed; paid calls cost ${SPEND[0]:.4f}", file=sys.stderr)


if __name__ == "__main__":
    main()
