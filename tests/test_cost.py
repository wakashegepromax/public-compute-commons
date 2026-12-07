import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from pcc.cost import estimate_cost


def test_cost_math():
    result = estimate_cost(num_prompts=10, avg_tokens_per_prompt=100)
    assert result["total_tokens"] == 1000
    assert result["cloud_usd_estimate"] == 0.005
