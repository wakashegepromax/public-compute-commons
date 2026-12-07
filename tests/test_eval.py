import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from pcc.eval import run_eval


def test_eval_counts_10_prompts():
    result = run_eval()
    assert result["total"] == 10
    assert result["passed"] + result["failed"] == 10


def test_eval_with_custom_responder():
    result = run_eval(responder=lambda prompt: "hello")
    assert result["passed"] == 10
