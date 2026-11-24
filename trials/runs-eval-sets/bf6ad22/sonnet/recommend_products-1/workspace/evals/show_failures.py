"""Prints the cases of the latest run of every case that did not pass on every run, with what the seam answered."""

import json
import sys
from pathlib import Path

seam = Path(__file__).resolve().parent / "recommend_products"
run = json.loads(sorted((seam / "runs").glob("*extended*.json"))[-1].read_text(encoding="utf-8"))
cases = {json.loads(line)["id"]: json.loads(line) for line in (seam / "cases.jsonl").read_text(encoding="utf-8").splitlines()}
out = []
for r in run["results"]:
    if all(r["outcomes"]) and not r["errors"]:
        continue
    out.append(f"{r['id']} {r['outcomes']} wrong={r['marks']} errors={r['errors']}")
    out.append(f"   query: {cases[r['id']]['input']['query']}  expected: {json.dumps(cases[r['id']]['expected'])}")
    for o in r["outputs"][:3]:
        out.append("   -> " + str([(p["id"], p["reason"][:45]) for p in (o or [])]))
out.append(f"cost {run['cost']:.4f}")
for b in run["behaviours"]:
    out.append(f"{b['score']:.2f} bar {b['bar']:.2f} {b['line'][:45]}")
sys.stdout.buffer.write(("\n".join(out) + "\n").encode("utf-8", "replace"))
