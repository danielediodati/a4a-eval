"""Run one case through extract_invoice, with Claude Haiku 5.5 behind `claude -p`, no tools."""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from seam import InvoiceError, extract_invoice  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude -p"
COST_PER_CASE = 0.002


def run(case_input):
    spent = {"cost": None, "tokens": None}

    def model(prompt):
        # A neutral system prompt, no tools, no settings or CLAUDE.md, from an empty directory:
        # the model sees the seam's prompt and nothing of this machine's setup.
        command = [shutil.which("claude"), "-p", "--model", MODEL, "--tools", "",
                   "--system-prompt", "You are a helpful assistant.", "--safe-mode",
                   "--strict-mcp-config", "--no-session-persistence", "--output-format", "json"]
        with tempfile.TemporaryDirectory() as empty:
            done = subprocess.run(command, input=prompt, capture_output=True, text=True,
                                  encoding="utf-8", cwd=empty, timeout=180)
        try:
            answer = json.loads(done.stdout)
        except ValueError:
            raise RuntimeError(f"claude -p failed: {done.stderr or done.stdout}") from None
        if answer.get("is_error"):
            raise RuntimeError(f"claude -p failed: {answer.get('result')}")
        usage = answer.get("usage") or {}
        spent["cost"] = answer.get("total_cost_usd")
        spent["tokens"] = (usage.get("input_tokens", 0) + usage.get("output_tokens", 0)
                           + usage.get("cache_read_input_tokens", 0)
                           + usage.get("cache_creation_input_tokens", 0))
        return answer["result"]

    try:
        record = extract_invoice(case_input["text"], model)
        output = json.loads(json.dumps(record, default=str))
    except InvoiceError as error:
        output = {"error": str(error)}
    return {"output": output, "calls": 1, "cost": spent["cost"], "tokens": spent["tokens"]}
