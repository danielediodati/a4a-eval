"""Adapter: run one case through seam.extract_invoice, with `claude -p` as its model."""

import json
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from seam import InvoiceError, extract_invoice  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.0006


def run(case_input):
    spent = []

    def model(prompt):
        command = [shutil.which("claude"), "-p", "--model", MODEL, "--tools", "", "--output-format", "json",
                   "--setting-sources", "", "--strict-mcp-config", "--no-session-persistence",
                   "--system-prompt", "You are a helpful assistant."]
        # The CLI process sometimes crashes or hangs and returns no answer. Only that is tried again: an
        # answer of the model, right or wrong, is never asked twice.
        for attempt in range(3):
            try:
                done = subprocess.run(command, input=prompt, capture_output=True, text=True, encoding="utf-8",
                                      cwd=tempfile.gettempdir(), timeout=90)
                reply = json.loads(done.stdout)
                if done.returncode == 0 and not reply.get("is_error"):
                    break
                failure = f"exit {done.returncode}: {str(reply.get('result'))[:500]}"
            except subprocess.TimeoutExpired:
                failure = "timed out"
            except ValueError:
                failure = f"exit {done.returncode}: {done.stderr[:500]}"
            time.sleep(2 * (attempt + 1))
        else:
            # Raised, apart from InvoiceError: the runner records it as an error, not an answer.
            raise RuntimeError(f"claude failed: {failure}")
        spent.append(reply)
        return reply["result"]

    try:
        record = extract_invoice(case_input["text"], model)
        # Dates and Decimals as strings, so the run file holds them as they are.
        output = json.loads(json.dumps(record, default=str))
    except InvoiceError as error:
        output = {"error": str(error)}
    result = {"output": output, "calls": len(spent)}
    if spent:
        result["cost"] = sum(r["total_cost_usd"] for r in spent)
    return result
