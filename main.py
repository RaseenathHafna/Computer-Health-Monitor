"""Run all health checks. Options: --summary, --report."""

import json
import os
import sys
from collections import Counter
from datetime import datetime

from checks import (DiskSpaceCheck, FileAgeCheck, FolderSizeCheck,
                    LargeFileCheck, WebsiteCheck)
from config import BASE_DIR, load_config
from uptime import print_report

HISTORY_FILE = os.path.join(BASE_DIR, "history.json")
MAX_RUNS = 50

COLOURS = {
    "OK": "\033[92m",
    "WARN": "\033[93m",
    "FAIL": "\033[91m"
}

RESET = "\033[0m"


def build_checks(cfg):
    checks = [
        DiskSpaceCheck(BASE_DIR, cfg["min_free_percent"])
    ]

    for folder in cfg["folders"]:
        checks.append(
            FolderSizeCheck("Folder size", folder, cfg["max_folder_mb"])
        )

        checks.append(
            LargeFileCheck("Large file", folder, cfg["max_file_mb"])
        )

    if cfg.get("backup_folder"):
        checks.append(
            FileAgeCheck(
                "Backup age",
                cfg["backup_folder"],
                cfg["max_backup_age_days"]
            )
        )

    for site in cfg.get("sites", []):
        checks.append(
            WebsiteCheck(
                site["url"],
                cfg.get("timeout_seconds", 5),
                cfg.get("slow_ms", 1500),
                site.get("expected_word", "")
            )
        )

    return checks


def load_history():
    try:
        with open(HISTORY_FILE, encoding="utf-8") as f:
            return json.load(f)

    except (OSError, ValueError):
        return []


def save_run(results):
    history = load_history()

    history.append({
        "time": datetime.now().isoformat(timespec="seconds"),
        "results": results
    })

    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(history[-MAX_RUNS:], f, indent=2)


def print_summary():
    history = load_history()
    failures = Counter()

    for run in history:
        for item in run["results"]:
            failures[item["name"]] += (
                item["status"] == "FAIL"
            )

    print(f"Failures in the last {len(history)} run(s):")

    for name, count in failures.most_common():
        print(f"  {name}: {count}")


def main():
    os.system("")

    if "--summary" in sys.argv:
        print_summary()
        return

    if "--report" in sys.argv:
        print_report()
        return

    results = []

    for check in build_checks(load_config()):
        r = check.run()
        results.append(r)
        print(
            f"{COLOURS[r['status']]}"
            f"{r['status']:<5}"
            f"{RESET} {r['name']}: {r['detail']}"
        )

    save_run(results)


if __name__ == "__main__":
    main()