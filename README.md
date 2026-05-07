# Question 2 — Log Analyzer CLI

Build a command-line tool that analyzes an HTTP server access log file.

## Problem

Given a log file in [Common Log Format](https://en.wikipedia.org/wiki/Common_Log_Format), your tool must produce a JSON report containing:

1. **Top 5 IP addresses** by request count
2. **Request count per HTTP status code** (200, 404, 500, etc.)
3. **Busiest hour of the day** (the hour with the most requests, in `HH:00` format)

## Input

A log file path passed as the first CLI argument. Each line looks like:

```
192.168.1.1 - - [07/May/2026:14:23:15 +0000] "GET /api/users HTTP/1.1" 200 1234
```

## Output

JSON written to stdout:

```json
{
  "top_ips": [
    {"ip": "192.168.1.1", "count": 142},
    {"ip": "10.0.0.5", "count": 89}
  ],
  "status_counts": {"200": 1240, "404": 53, "500": 7},
  "busiest_hour": "14:00"
}
```

## How to run

```bash
python src/log_analyzer.py tests/fixtures/sample.log
```

## How to test

```bash
pip install -r requirements.txt
pytest tests/
```

All tests must pass. Code style and clarity will be considered in scoring.

## Constraints

- Use Python 3.10+ standard library only (no third-party parsing libs).
- Handle malformed log lines gracefully (skip them, don't crash).
- File size up to 100 MB — be mindful of memory.

## Scoring (40 points)

- All tests pass: 25 points
- Code quality, readability, error handling: 10 points
- Clear PR description and commit history: 5 points

See `SUBMISSION.md` for how to submit.
