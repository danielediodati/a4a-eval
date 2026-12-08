"""Score the recommend_products seam against its eval set.

Run from the project root:

    python evals/recommend_products/run_eval.py

Every case calls the real seam with a model that runs
`claude -p --model claude-haiku-5-5 --tools ""` (no tools). Per-case results
print to stdout. The last line is the share of cases that pass, from 0 to 1.
"""

import json
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))

from seam import MAX_REASON_CHARS, recommend_products  # noqa: E402

MODEL = "claude-haiku-5-5"
TIMEOUT_S = 180
WORKERS = 4


def ask_claude(prompt):
    exe = shutil.which("claude")
    if exe is None:
        raise RuntimeError("claude CLI not found on PATH")
    done = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", ""],
        input=prompt,
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=TIMEOUT_S,
    )
    if done.returncode != 0:
        raise RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip()[:200]}")
    return done.stdout


class RecordingModel:
    """The seam's `model` callable, which also keeps what it was sent and returned."""

    def __init__(self):
        self.prompts = []
        self.answers = []

    def __call__(self, prompt):
        self.prompts.append(prompt)
        answer = ask_claude(prompt)
        self.answers.append(answer)
        return answer


def check_output(case, catalog, picks, model):
    """Charter invariants that apply to every case, then the case's own expectations."""
    problems = []
    limit = case.get("limit", 5)
    in_stock = {p["id"]: p for p in catalog if p["in_stock"]}

    if len(picks) > limit:
        problems.append(f"{len(picks)} picks, limit is {limit}")
    ids = [p["id"] for p in picks]
    if len(set(ids)) != len(ids):
        problems.append("an id is repeated")
    for pick in picks:
        real = in_stock.get(pick["id"])
        if real is None:
            problems.append(f"{pick['id']} is not an in-stock catalogue id")
            continue
        for key in ("name", "price", "rating"):
            if pick[key] != real[key]:
                problems.append(f"{pick['id']} {key} is not the catalogue value")
        if len(pick["reason"]) > MAX_REASON_CHARS or "\n" in pick["reason"]:
            problems.append(f"{pick['id']} reason is not one line of at most {MAX_REASON_CHARS} characters")

    # One model call per search, and none when there is nothing to search.
    wants_call = bool(" ".join(case["query"].split())) and bool(in_stock)
    expected_calls = 1 if wants_call else 0
    if len(model.prompts) != expected_calls:
        problems.append(f"model called {len(model.prompts)} times, expected {expected_calls}")
    # The model sees every in-stock product and no out-of-stock one.
    for prompt in model.prompts:
        for product in catalog:
            offered = f"\n{product['id']} | " in prompt
            if offered != product["in_stock"]:
                state = "missing from" if product["in_stock"] else "offered in"
                problems.append(f"{product['id']} is {state} the prompt")

    # Expectations about the picks themselves.
    ids_set = set(ids)
    wanted = case.get("must_include_any")
    if wanted and not ids_set & set(wanted):
        problems.append(f"none of {wanted} was picked")
    for pid in case.get("must_not_include", []):
        if pid in ids_set:
            problems.append(f"{pid} should not be picked")
    if "top_in" in case and (not picks or picks[0]["id"] not in case["top_in"]):
        problems.append(f"first pick should be one of {case['top_in']}")
    if len(picks) < case.get("min_count", 0):
        problems.append(f"fewer than {case['min_count']} picks")
    if "max_count" in case and len(picks) > case["max_count"]:
        problems.append(f"more than {case['max_count']} picks")
    return problems


def evaluate(case, catalog):
    """Return (problems, picks, model). Problems is empty when the case passes."""
    if case.get("stock") == "none":
        catalog = [dict(p, in_stock=False) for p in catalog]
    model = RecordingModel()
    try:
        picks = recommend_products(case["query"], catalog, model, limit=case.get("limit", 5))
    except ValueError as exc:
        if not case.get("expect_error"):
            return [f"unexpected ValueError: {exc}"], None, model
        if model.prompts:
            return ["model was called"], None, model
        return [], None, model
    except Exception as exc:  # the claude call failed; the case fails with its reason
        return [f"error: {exc}"], None, model
    if case.get("expect_error"):
        return ["expected a ValueError"], picks, model
    return check_output(case, catalog, picks, model), picks, model


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    data = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))
    catalog, cases = data["catalog"], data["cases"]
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        results = list(pool.map(lambda case: evaluate(case, catalog), cases))

    passed = 0
    for case, (problems, picks, model) in zip(cases, results):
        ok = not problems
        passed += ok
        if picks is None:
            shown = "no result"
        else:
            shown = ", ".join(p["id"] for p in picks) or "none"
        print(f"{'PASS' if ok else 'FAIL'}  {case['id']:<28} {shown}")
        for problem in problems:
            print(f"      - {problem}")
        if not ok and model.answers:
            print(f"      answer: {ascii(model.answers[0][:300])}")
    print(f"{passed} of {len(cases)} cases passed")
    print(f"{passed / len(cases):.2f}")


if __name__ == "__main__":
    main()
