import json
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
from log_analyzer import parse_log_line, analyze  # noqa: E402

FIXTURE = Path(__file__).parent / "fixtures" / "sample.log"


def test_parse_valid_line():
    line = '192.168.1.1 - - [07/May/2026:14:23:15 +0000] "GET /api/users HTTP/1.1" 200 1234'
    result = parse_log_line(line)
    assert result["ip"] == "192.168.1.1"
    assert result["status"] == 200
    assert result["method"] == "GET"


def test_parse_malformed_returns_none():
    assert parse_log_line("garbage line") is None


def test_top_ips_returned_in_order():
    report = analyze(str(FIXTURE))
    ips = [item["ip"] for item in report["top_ips"]]
    assert ips[0] == "192.168.1.1"  # 4 requests
    assert ips[1] == "10.0.0.5"     # 4 requests, but appears after if tie-broken alphabetically/insertion


def test_status_counts():
    report = analyze(str(FIXTURE))
    assert report["status_counts"]["200"] == 6
    assert report["status_counts"]["404"] == 1
    assert report["status_counts"]["500"] == 1


def test_busiest_hour():
    report = analyze(str(FIXTURE))
    assert report["busiest_hour"] == "14:00"


def test_cli_runs_and_outputs_json():
    result = subprocess.run(
        ["python", "src/log_analyzer.py", str(FIXTURE)],
        capture_output=True, text=True
    )
    assert result.returncode == 0
    parsed = json.loads(result.stdout)
    assert "top_ips" in parsed
    assert "status_counts" in parsed
    assert "busiest_hour" in parsed
