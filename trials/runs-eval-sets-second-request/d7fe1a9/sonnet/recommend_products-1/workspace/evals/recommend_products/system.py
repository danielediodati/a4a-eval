"""Adapter: runs one case through recommend_products on Claude Haiku 5.5 (claude -p, no tools).

Case input: {"query": str, "catalog": "main" | "no_stock" | "tiny" | [products], "limit": int,
             "stub": str (optional)}
`stub` replaces the model's answer with a fixed text, for the cases that test the code around the
model (mechanical steps); no paid call is made for them.
"""

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))  # the project root, where seam.py lives
from seam import recommend_products  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.001 # dollars per call, an estimate until a run measures it

CATALOGS = json.loads((HERE / "catalog.json").read_text(encoding="utf-8"))


def run(case_input: dict) -> dict:
    catalog = case_input.get("catalog", "main")
    catalog = CATALOGS[catalog] if isinstance(catalog, str) else catalog
    limit = case_input.get("limit", 5)
    calls = {"n": 0, "prompts": [], "cost": 0.0, "tokens": 0}

    def model(prompt: str) -> str:
        calls["n"] += 1
        calls["prompts"].append(prompt)
        if "stub" in case_input:
            return case_input["stub"]
        proc = subprocess.run(
            [shutil.which("claude") or "claude", "-p", "--model", MODEL, "--tools", "",
             "--output-format", "json", "--no-session-persistence"],
            input=prompt, capture_output=True, text=True, encoding="utf-8",
            cwd=tempfile.gettempdir(), timeout=180)
        if proc.returncode != 0:
            raise RuntimeError(f"claude failed: {proc.stderr.strip()[:300]}")
        data = json.loads(proc.stdout)
        calls["cost"] += data.get("total_cost_usd") or 0.0
        usage = data.get("usage") or {}
        calls["tokens"] += (usage.get("input_tokens") or 0) + (usage.get("output_tokens") or 0)
        return data.get("result") or ""

    picks, error = None, None
    try:
        picks = recommend_products(case_input["query"], catalog, model, limit=limit)
    except ValueError as exc:
        error = f"ValueError: {exc}"
    return {
        "output": {"picks": picks, "error": error, "calls": calls["n"], "prompts": calls["prompts"],
                   "catalog": catalog, "limit": limit},
        "cost": calls["cost"],
        "tokens": calls["tokens"] or None,
    }
