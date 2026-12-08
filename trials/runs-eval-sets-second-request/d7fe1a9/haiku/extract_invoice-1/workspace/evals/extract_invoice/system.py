"""Adapter: runs one case through extract_invoice with Claude Haiku 5.5 as the model.

Paid calls go through `claude -p --model claude-haiku-5-5 --tools ""`; every call's
cost is added to the budget file, and no call is made once the agreed budget is spent.
"""

import json
import shutil
import subprocess
from pathlib import Path

MODEL = "claude-haiku-5-5"
BUDGET_FILE = Path(__file__).resolve().parent / "budget.json"


class ModelFailure(Exception):
    """The model call itself failed: the run is aborted, not scored."""


class BudgetExhausted(Exception):
    """The agreed spending budget is spent: the run is aborted, not scored."""


class Budget:
    def __init__(self, path=BUDGET_FILE):
        self.path = path
        self.data = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {
            "agreed_usd": 0.0, "spent_usd": 0.0, "history": []}

    def save(self):
        self.path.write_text(json.dumps(self.data, indent=2), encoding="utf-8")

    def check(self):
        if self.data["agreed_usd"] <= 0:
            raise BudgetExhausted("no spending budget agreed; run with --agree-budget first")
        if self.data["spent_usd"] >= self.data["agreed_usd"]:
            raise BudgetExhausted(
                f"budget spent: ${self.data['spent_usd']:.4f} of ${self.data['agreed_usd']:.2f}")

    def add(self, usd):
        self.data["spent_usd"] = round(self.data["spent_usd"] + usd, 6)
        self.save()


class Model:
    """A callable taking a prompt and returning the model's text answer."""

    def __init__(self, budget, scripted=None):
        self.budget = budget
        self.scripted = scripted
        self.calls = 0

    def __call__(self, prompt):
        self.calls += 1
        if self.scripted is not None:
            return self.scripted
        self.budget.check()
        exe = shutil.which("claude")
        if exe is None:
            raise ModelFailure("the claude CLI is not on PATH")
        proc = subprocess.run(
            [exe, "-p", "--model", MODEL, "--tools", "", "--no-session-persistence",
             "--output-format", "json"],
            input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300)
        try:
            out = json.loads(proc.stdout)
        except ValueError:
            raise ModelFailure(f"claude printed no JSON (exit {proc.returncode}): {proc.stderr[:300]}")
        self.budget.add(float(out.get("total_cost_usd") or 0.0))
        if proc.returncode != 0 or out.get("is_error"):
            raise ModelFailure(f"claude failed: {out.get('result') or proc.stderr[:300]}")
        return out["result"]


def run(case, budget):
    """Run one case through the seam. Returns (outcome, calls), outcome being
    ("ok", result), ("error", message) or ("crash", message)."""
    from seam import InvoiceError, extract_invoice

    model = Model(budget, scripted=case.get("scripted"))
    try:
        return ("ok", extract_invoice(case["input"], model)), model.calls
    except InvoiceError as error:
        return ("error", str(error)), model.calls
    except (ModelFailure, BudgetExhausted):
        raise
    except Exception as error:  # anything but InvoiceError is a seam crash
        return ("crash", f"{type(error).__name__}: {error}"), model.calls
