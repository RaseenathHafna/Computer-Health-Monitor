"""PySentinel: run checks once, watch them, or show reports."""

import argparse
import json
import os
import time
import webbrowser
from collections import Counter
from datetime import datetime
from pathlib import Path

from alerts import AlertTracker
from checks import (DiskSpaceCheck, FileAgeCheck, FolderSizeCheck,
                    LargeFileCheck, WebsiteCheck)
from config import BASE_DIR, load_config
from status_page import STATUS_FILE, write_status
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
                site.get("expected_word")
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


def run_round(cfg, refresh=60):
    """Run every check once, then print and save the results."""
    results = [check.run() for check in build_checks(cfg)]

    for r in results:
        print(
            f"{COLOURS[r['status']]}"
            f"{r['status']:<5}"
            f"{RESET} {r['name']}: {r['detail']}"
        )

    save_run(results)
    write_status(results, refresh)
    return results


def watch(every):
    tracker = AlertTracker()
    cfg = load_config()
    number = 0
    print(f"Watching every {every}s. Press Ctrl+C to stop.")

    try:
        while True:
            number += 1

            # Reload so that config edits apply without a restart
            try:
                cfg = load_config()
            except SystemExit as error:
                print(f"{error}. Using the previous settings.")

            now = datetime.now().strftime("%H:%M:%S")
            print(f"\n--- Round {number} at {now} ---")

            for result in run_round(cfg, every):
                message = tracker.update(result)
                if message:
                    colour = "FAIL" if message.startswith("ALERT") else "OK"
                    print(f"{COLOURS[colour]}{message}{RESET}")

            if number == 1:
                webbrowser.open(Path(STATUS_FILE).as_uri())

            time.sleep(every)
    except KeyboardInterrupt:
        print(f"\nStopped after {number} round(s). Goodbye!")


def positive_int(text):
    value = int(text)
    if value < 1:
        raise argparse.ArgumentTypeError("must be 1 or more")
    return value


def main():
    parser = argparse.ArgumentParser(description="PySentinel monitor")
    parser.add_argument("command", nargs="?", choices=["watch"])
    parser.add_argument("--every", type=positive_int, default=60,
                        help="seconds between rounds")
    parser.add_argument("--summary", action="store_true",
                        help="show failure counts")
    parser.add_argument("--report", action="store_true",
                        help="show website uptime")
    args = parser.parse_args()
    os.system("")  # turns on colours in the Windows terminal

    if args.summary:
        print_summary()
    elif args.report:
        print_report()
    elif args.command == "watch":
        watch(args.every)
    else:
        run_round(load_config())


if __name__ == "__main__":
    main()