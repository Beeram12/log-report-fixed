import json
import re
from collections import Counter
from pathlib import Path

REPORT = Path("/app/report.json")
ACCESS_LOG = Path("/app/access.log")


def _parse_access_log():
    paths, ips, total = Counter(), set(), 0
    with ACCESS_LOG.open() as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            match = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if match:
                paths[match.group(1)] += 1
    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


def _load_report():
    return json.loads(REPORT.read_text())


def test_summary_derived_from_access_log():
    """Success criterion 1: analysis uses /app/access.log (Apache combined log format)."""
    assert ACCESS_LOG.exists(), "access.log missing from environment"
    assert REPORT.exists(), "report.json not found"
    assert _load_report() == _parse_access_log()


def test_report_contains_required_keys():
    """Success criterion 2: /app/report.json includes total_requests, unique_ips, and top_path."""
    report = _load_report()
    for key in ("total_requests", "unique_ips", "top_path"):
        assert key in report, f"missing key {key!r}"


def test_total_requests():
    """Success criterion 3: total_requests equals the number of non-empty log lines."""
    assert _load_report()["total_requests"] == _parse_access_log()["total_requests"]


def test_unique_ips():
    """Success criterion 4: unique_ips equals the count of distinct client IPs."""
    assert _load_report()["unique_ips"] == _parse_access_log()["unique_ips"]


def test_top_path():
    """Success criterion 5: top_path is the most frequent request path."""
    assert _load_report()["top_path"] == _parse_access_log()["top_path"]
