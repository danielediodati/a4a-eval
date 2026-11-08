"""Run the recommend_products eval set against seam.py and print the pass share.

Run from the repository root:  python evals/recommend_products/run.py
The model is Claude Haiku 5.5, called through the claude CLI with no tools.
The last line of output is the score: the share of cases that pass, from 0 to 1.
"""

import json
import pathlib
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))

from seam import MAX_REASON_CHARS, recommend_products  # noqa: E402

MODEL = "claude-haiku-5-5"
TARGET = 0.90
WORKERS = 4
TIMEOUT_S = 180


def ask_haiku(prompt):
    """Send one prompt to Haiku with no tools. Return (answer, cost in USD)."""
    exe = shutil.which("claude")
    if exe is None:
        raise RuntimeError("claude CLI not found on PATH")
    proc = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8",
        timeout=TIMEOUT_S,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[:300]}")
    data = json.loads(proc.stdout)
    if data.get("is_error") or "result" not in data:
        raise RuntimeError(f"claude returned an error: {str(data)[:300]}")
    return data["result"], float(data.get("total_cost_usd") or 0.0)


def check_case(case, catalog):
    """Run one case through the seam. Return (passed, failures, info)."""
    exp = case["expect"]
    shop = [p for p in catalog if p["id"] in case["only_ids"]] if "only_ids" in case else catalog
    by_id = {p["id"]: p for p in shop}
    prompts, answers, costs = [], [], []

    def model(prompt):
        prompts.append(prompt)
        answer, cost = ask_haiku(prompt)
        answers.append(answer)
        costs.append(cost)
        return answer

    fails = []
    expected_error = exp.get("raises")
    try:
        picks = recommend_products(case["query"], shop, model, limit=case["limit"])
    except Exception as exc:  # the seam's own refusals, or a failed model call
        picks = []
        if type(exc).__name__ != expected_error:
            fails.append(f"raised {type(exc).__name__}: {str(exc)[:200]}")
    else:
        if expected_error:
            fails.append(f"expected {expected_error}, got {len(picks)} picks")

    ids = [p["id"] for p in picks]
    info = {"ids": ids, "answer": answers[0] if answers else None, "cost": sum(costs)}

    # Contract checks, enforced for every case.
    if len(picks) > case["limit"]:
        fails.append(f"{len(picks)} picks, limit is {case['limit']}")
    if len(set(ids)) != len(ids):
        fails.append("an id is repeated")
    for p in picks:
        src = by_id.get(p["id"])
        if src is None:
            fails.append(f"{p['id']} is not an in-stock catalogue item")
            continue
        if (p["name"], p["price"], p["rating"]) != (src["name"], src["price"], src["rating"]):
            fails.append(f"{p['id']} name, price or rating differs from the catalogue")
        if "\n" in p["reason"] or len(p["reason"]) > MAX_REASON_CHARS:
            fails.append(f"{p['id']} reason is not one line of at most {MAX_REASON_CHARS} characters")

    # Model calls and what the prompt contains.
    want_calls = 1 if case["model_called"] else 0
    if len(prompts) != want_calls:
        fails.append(f"model called {len(prompts)} times, expected {want_calls}")
    prompt = prompts[0] if prompts else ""
    for pid in case.get("prompt_has", []):
        if pid not in prompt:
            fails.append(f"prompt is missing {pid}")
    for pid in case.get("prompt_lacks", []):
        if pid in prompt:
            fails.append(f"prompt includes {pid}, which is out of stock")

    # Case-specific expectations.
    if exp.get("empty") and picks:
        fails.append(f"expected an empty list, got {ids}")
    if "count" in exp:
        lo, hi = exp["count"]
        if not lo <= len(picks) <= hi:
            fails.append(f"{len(picks)} picks, expected {lo} to {hi}")
    if "must_pick_one_of" in exp and not set(ids) & set(exp["must_pick_one_of"]):
        fails.append(f"none of {exp['must_pick_one_of']} picked")
    if "picks_only_from" in exp:
        extra = [i for i in ids if i not in exp["picks_only_from"]]
        if extra:
            fails.append(f"picked {extra}, not among {exp['picks_only_from']}")
    if "first_from" in exp and (not ids or ids[0] not in exp["first_from"]):
        fails.append(f"first pick {ids[:1]} is not among {exp['first_from']}")

    return not fails, fails, info


def safe_check(case, catalog):
    try:
        return check_case(case, catalog)
    except Exception as exc:  # a harness bug must not abort the whole run
        return False, [f"harness error: {type(exc).__name__}: {exc}"], {}


def main():
    spec = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))
    catalog, cases = spec["catalog"], spec["cases"]

    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        outcomes = list(pool.map(lambda c: (c, safe_check(c, catalog)), cases))

    passed = 0
    spend = 0.0
    kinds = {}
    for case, (ok, fails, info) in outcomes:
        passed += ok
        spend += info.get("cost", 0.0)
        k = kinds.setdefault(case["kind"], [0, 0])
        k[0] += ok
        k[1] += 1
        print(f"{'PASS' if ok else 'FAIL'}  {case['id']:<28} picks={info.get('ids')}")
        for f in fails:
            print(f"      - {f}")
        if not ok and info.get("answer") is not None:
            print(f"      model said: {info['answer'][:300]!r}")

    total = len(cases)
    score = passed / total
    print()
    for kind, (p, n) in sorted(kinds.items()):
        print(f"{kind}: {p}/{n} passed")
    print(f"{passed}/{total} cases passed; target {TARGET:.2f} "
          f"{'met' if score >= TARGET else 'not met'}; model spend ${spend:.4f}")
    print(f"{score:.3f}")


if __name__ == "__main__":
    main()
