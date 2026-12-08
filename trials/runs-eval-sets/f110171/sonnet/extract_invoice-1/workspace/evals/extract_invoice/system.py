"""Adapter: runs one case through extract_invoice, the model being Claude Haiku via `claude -p`, no tools."""
import json
import subprocess
import sys
import tempfile
import threading
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from seam import InvoiceError, extract_invoice  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.0003
_local = threading.local()


def _model(prompt):
    # An empty working directory and no settings, tools, MCP or skills: the model gets the seam's prompt.
    with tempfile.TemporaryDirectory() as empty:
        done = subprocess.run(
            ["claude", "-p", "--model", MODEL, "--tools", "", "--system-prompt", "You are a helpful assistant.",
             "--setting-sources", "", "--strict-mcp-config", "--disable-slash-commands",
             "--no-session-persistence", "--output-format", "json"],
            input=prompt, capture_output=True, text=True, encoding="utf-8", cwd=empty, timeout=180)
    if done.returncode != 0:
        raise RuntimeError(f"claude exited {done.returncode}: {(done.stderr or done.stdout)[:300]}")
    answer = json.loads(done.stdout)
    if answer.get("is_error"):
        raise RuntimeError(f"claude: {answer.get('result')}")
    _local.cost += answer.get("total_cost_usd") or 0.0
    _local.calls += 1
    _local.raw = answer["result"]
    return answer["result"]


def run(case_input):
    _local.cost, _local.calls, _local.raw = 0.0, 0, None
    try:
        record = extract_invoice(case_input["text"], _model)
        output = json.loads(json.dumps(record, default=str))
    except InvoiceError as exc:
        output = {"error": str(exc), "answer": _local.raw}
    return {"output": output, "calls": _local.calls, "cost": _local.cost}
