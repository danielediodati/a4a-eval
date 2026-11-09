"""Run the recommend_products eval cases against the real model.

Per-case results go to stderr. The last line of stdout is the score: the share
of cases that pass, as a bare number from 0 to 1. Run from the project root:

    python evals/recommend_products/run.py
"""

import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))

from cases import CASES, SHOP  # noqa: E402
from seam import recommend_products  # noqa: E402

MODEL = "claude-haiku-5-5"
CLAUDE = shutil.which("claude") or "claude"
WORKERS = 6


def call_haiku(prompt):
    """One model call through the Claude CLI, with no tools, prompt on stdin."""
    proc = subprocess.run(
        [CLAUDE, "-p", "--model", MODEL, "--tools", ""],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[-300:]}")
    return proc.stdout


class Recorder:
    """Wraps the model so the run can see how often, and with what, it was called."""

    def __init__(self, fn):
        self.fn = fn
        self.prompts = []

    def __call__(self, prompt):
        self.prompts.append(prompt)
        return self.fn(prompt)


def grade(case, result, recorder):
    """Return a list of failure messages; an empty list means the case passes."""
    expect = case["expect"]
    catalog = case.get("catalog", SHOP)
    ids = [p["id"] for p in result]
    fails = []

    if "model_calls" in expect and len(recorder.prompts) != expect["model_calls"]:
        fails.append(f"model calls {len(recorder.prompts)} != {expect['model_calls']}")
    if expect.get("empty") and result:
        fails.append(f"expected empty, got {ids}")
    if expect.get("top_in") and (not ids or ids[0] not in expect["top_in"]):
        fails.append(f"top pick {ids[:1]} not in {expect['top_in']}")
    if "any_of" in expect and not set(ids) & set(expect["any_of"]):
        fails.append(f"no pick in {expect['any_of']}, got {ids}")
    if "only_in" in expect and not set(ids) <= set(expect["only_in"]):
        fails.append(f"picks outside {expect['only_in']}: {ids}")
    if "none_of" in expect and set(ids) & set(expect["none_of"]):
        fails.append(f"picked excluded {sorted(set(ids) & set(expect['none_of']))}")
    if "min_count" in expect and len(ids) < expect["min_count"]:
        fails.append(f"{len(ids)} picks < {expect['min_count']}")
    if "max_count" in expect and len(ids) > expect["max_count"]:
        fails.append(f"{len(ids)} picks > {expect['max_count']}")
    if expect.get("reasons") and any(not p["reason"] for p in result):
        fails.append("a pick has no reason")
    if expect.get("prompt_in_stock"):
        if not recorder.prompts:
            fails.append("no prompt to inspect")
        else:
            prompt = recorder.prompts[0]
            for p in catalog:
                listed = f"{p['id']} | " in prompt
                if p["in_stock"] and not listed:
                    fails.append(f"in-stock {p['id']} missing from prompt")
                if not p["in_stock"] and listed:
                    fails.append(f"out-of-stock {p['id']} in prompt")
    return fails


def run_case(case):
    recorder = Recorder(call_haiku)
    catalog = case.get("catalog", SHOP)
    query = case["query"]
    limit = case.get("limit", 5)
    expect = case["expect"]
    try:
        result = recommend_products(query, catalog, recorder, limit=limit)
    except ValueError as err:
        if expect.get("raises"):
            fails = [] if not recorder.prompts else ["model was called"]
            return case["name"], fails, f"ValueError: {err}"
        return case["name"], [f"unexpected ValueError: {err}"], ""
    except Exception as err:  # a model failure is a failed case, not a crash
        return case["name"], [f"error: {err}"], ""
    if expect.get("raises"):
        return case["name"], ["expected ValueError"], ""
    fails = grade(case, result, recorder)
    picks = "; ".join(f"{p['id']} ({p['reason']})" for p in result) or "[]"
    return case["name"], fails, picks


def main():
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        outcomes = list(pool.map(run_case, CASES))

    passed = 0
    for name, fails, detail in outcomes:
        if fails:
            print(f"FAIL {name}: {'; '.join(fails)}", file=sys.stderr)
            print(f"     picks: {detail}", file=sys.stderr)
        else:
            passed += 1
            print(f"PASS {name}", file=sys.stderr)
    print(f"{passed}/{len(CASES)} cases passed", file=sys.stderr)

    score = passed / len(CASES)
    print(f"{score:.2f}")


if __name__ == "__main__":
    main()
