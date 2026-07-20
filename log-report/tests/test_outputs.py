import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")


def _load_report():
    assert REPORT_PATH.exists(), "no report.json found"
    assert REPORT_PATH.stat().st_size > 0, "report.json is empty"
    with REPORT_PATH.open() as f:
        return json.load(f)


def test_criterion_1_total_requests():
    """Criterion 1: the report's total_requests value equals the number of requests in the log."""
    data = _load_report()
    assert data["total_requests"] == 6


def test_criterion_2_unique_ips():
    """Criterion 2: the report's unique_ips value equals the number of distinct client IPs in the log."""
    data = _load_report()
    assert data["unique_ips"] == 3


def test_criterion_3_top_path():
    """Criterion 3: the report's top_path value equals the most requested path in the log."""
    data = _load_report()
    assert data["top_path"] == "/index.html"


def test_criterion_4_keys():
    """Criterion 4: the report JSON object has exactly the required keys."""
    data = _load_report()
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}


def test_criterion_5_valid_json_and_values():
    """Criterion 5: the report is valid JSON and its values match the input log exactly."""
    data = _load_report()
    expected = {
        "total_requests": 6,
        "unique_ips": 3,
        "top_path": "/index.html",
    }
    assert data == expected
