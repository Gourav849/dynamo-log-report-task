import json
from pathlib import Path


def test_report_exists_and_is_json_object():
    """Criterion 1: the agent created /app/report.json with a JSON object payload."""
    report_path = Path("/app/report.json")
    assert report_path.exists(), "no report.json found"
    with report_path.open() as handle:
        payload = json.load(handle)
    assert isinstance(payload, dict), "report.json must contain a JSON object"
    assert set(payload.keys()) == {"total_requests", "unique_ips", "top_path"}


def test_request_and_ip_counts_are_correct():
    """Criterion 2: the report records the correct request and unique IP totals."""
    with Path("/app/report.json").open() as handle:
        payload = json.load(handle)
    assert payload["total_requests"] == 6, "total_requests should be 6"
    assert payload["unique_ips"] == 3, "unique_ips should be 3"


def test_top_path_is_the_most_frequent_path():
    """Criterion 3: the report identifies the most frequently requested path."""
    with Path("/app/report.json").open() as handle:
        payload = json.load(handle)
    assert payload["top_path"] == "/index.html", "top_path should be /index.html"
