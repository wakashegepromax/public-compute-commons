import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from pcc.check import check, suggested_model


def test_check_returns_expected_keys():
    result = check()
    assert "ram_gb" in result
    assert "cpu_count" in result
    assert "suggested_model" in result
    assert "disk_free_gb" in result


def test_suggested_model_by_ram():
    assert "1B" in suggested_model(4)
    assert "3B" in suggested_model(12)
    assert "7-8B" in suggested_model(32)
