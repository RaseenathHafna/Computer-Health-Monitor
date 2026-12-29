"""Saves website results to uptime.csv and builds the uptime report."""

import csv
import os
from collections import defaultdict
from datetime import datetime

from config import BASE_DIR

UPTIME_FILE = os.path.join(BASE_DIR, "uptime.csv")
FIELDS = ["time", "url", "status_code", "response_ms", "status"]


def log_uptime(url, code, response_ms, status):
    """Append one row, adding the header if the file is new."""
    try:
        with open(UPTIME_FILE, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)

            if f.tell() == 0:
                writer.writerow(FIELDS)

            now = datetime.now().isoformat(timespec="seconds")
            writer.writerow([now, url, code, response_ms, status])
    except OSError as error:
        print(f"Could not write uptime.csv: {error}")


def site_stats(rows):
    """Return (uptime %, up count, average ms or None) for one site."""
    # A slow (WARN) site still counts as up
    up = [r for r in rows if r["status"] != "FAIL"]
    times = [int(r["response_ms"]) for r in up]
    percent = len(up) / len(rows) * 100 if rows else 0.0
    average = sum(times) / len(times) if times else None
    return percent, len(up), average


def print_report():
    """Print uptime % and average response time for each site."""
    try:
        with open(UPTIME_FILE, newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
    except FileNotFoundError:
        rows = []

    if not rows:
        print("No uptime data yet. Run: python main.py")
        return

    sites = defaultdict(list)
    for row in rows:
        sites[row["url"]].append(row)

    print("Website uptime report")

    for url, checks in sites.items():
        percent, up, average = site_stats(checks)
        shown = "N/A" if average is None else f"{average:.0f} ms"

        print(f"\n  {url}")
        print(f"    Uptime: {percent:.1f}% ({up}/{len(checks)})")
        print(f"    Average response: {shown}")