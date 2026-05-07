"""
Log Analyzer CLI

Usage:
    python src/log_analyzer.py <path_to_log_file>

Reads an HTTP access log in Common Log Format and prints a JSON report
to stdout with top IPs, status code counts, and the busiest hour.
"""
import sys
import json


def parse_log_line(line: str) -> dict | None:
    """
    Parse a single log line. Return a dict with keys:
        ip, timestamp, method, path, status, size
    Return None if the line is malformed.

    Example line:
        192.168.1.1 - - [07/May/2026:14:23:15 +0000] "GET /api/users HTTP/1.1" 200 1234
    """
    # TODO: implement
    raise NotImplementedError


def analyze(log_path: str) -> dict:
    """
    Read the log file at log_path and return a report dict with keys:
        top_ips: list of {"ip": str, "count": int}, top 5
        status_counts: dict of status_code (str) -> count (int)
        busiest_hour: str in "HH:00" format
    """
    # TODO: implement
    raise NotImplementedError


def main():
    if len(sys.argv) != 2:
        print("Usage: python log_analyzer.py <log_file>", file=sys.stderr)
        sys.exit(1)
    report = analyze(sys.argv[1])
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
