"""
monitor.py - A quick health report of your computer.

Shows disk space, the size of a folder and its largest files,
then appends a one-line summary to health_log.txt.

Uses only the Python standard library.
Run with:  python monitor.py
"""

import heapq
import os
import shutil
import sys
from datetime import datetime

# The log is kept next to this script, wherever you run it from.
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_FILE = os.path.join(SCRIPT_DIR, "health_log.txt")

TOP_N = 5                  # how many large files to show
BYTES_PER_GB = 1024 ** 3   # 1 GB = 1,073,741,824 bytes
LINE_WIDTH = 60            # width of the report separators


def human_size(num_bytes):
    """Turn a byte count into readable text, e.g. 5242880 -> '5.0 MB'."""
    if num_bytes < 1024:
        return f"{num_bytes} B"

    size = float(num_bytes)
    for unit in ("KB", "MB", "GB", "TB"):
        size /= 1024
        # round() stops results like '1024.0 KB' (shows '1.0 MB' instead)
        if round(size, 1) < 1024:
            return f"{size:.1f} {unit}"

    return f"{size / 1024:.1f} PB"


def disk_usage(path):
    """Return (total, used, free) space of the drive holding path, in GB."""
    usage = shutil.disk_usage(path)
    return (
        usage.total / BYTES_PER_GB,
        usage.used / BYTES_PER_GB,
        usage.free / BYTES_PER_GB,
    )


def scan_files(path):
    """
    Walk through path once and collect every readable file.

    Returns (files, skipped):
        files   - list of (size, filepath) tuples
        skipped - number of files/folders that could not be read
    """
    files = []
    skipped = 0

    def on_walk_error(_error):
        # os.walk calls this when a folder cannot be opened
        nonlocal skipped
        skipped += 1

    for root, _dirs, names in os.walk(path, onerror=on_walk_error):
        for name in names:
            filepath = os.path.join(root, name)
            try:
                # Skip shortcuts (symlinks) so nothing is counted twice
                if os.path.islink(filepath):
                    continue
                files.append((os.path.getsize(filepath), filepath))
            except OSError:
                # Covers PermissionError, deleted files, very long paths
                skipped += 1

    return files, skipped


def folder_size(path, files=None):
    """Return the total size in bytes of all files inside path."""
    if files is None:
        files, _ = scan_files(path)
    return sum(size for size, _ in files)


def largest_files(path, n, files=None):
    """Return the n biggest files as (size, filepath), largest first."""
    if files is None:
        files, _ = scan_files(path)
    # heapq.nlargest is faster than sorting the whole list
    return heapq.nlargest(n, files)


def ask_folder():
    """
    Ask which folder to scan until a valid one is given.

    Pressing Enter selects the current folder.
    """
    while True:
        text = input("Folder to scan (press Enter for current folder): ")
        # Remove spaces and the quotes added by Windows 'Copy as path'
        text = text.strip().strip('"').strip("'")

        if not text:
            return os.getcwd()

        path = os.path.abspath(os.path.expanduser(text))
        if os.path.isdir(path):
            return path

        print(f"Sorry, '{text}' is not a folder that exists. Try again.\n")


def print_report(path, timestamp, disk, total_size, top_files,
                 file_count, skipped):
    """Print all the results as a neat report."""
    total, used, free = disk
    free_percent = free / total * 100 if total else 0.0

    print()
    print("=" * LINE_WIDTH)
    print("COMPUTER HEALTH REPORT".center(LINE_WIDTH))
    print("=" * LINE_WIDTH)
    print(f"Time   : {timestamp}")
    print(f"Folder : {path}")

    print("-" * LINE_WIDTH)
    print("DISK SPACE")
    print(f"  Total : {total:10.2f} GB")
    print(f"  Used  : {used:10.2f} GB")
    print(f"  Free  : {free:10.2f} GB  ({free_percent:.1f}% free)")

    print("-" * LINE_WIDTH)
    print("FOLDER SIZE")
    print(f"  Size  : {human_size(total_size)}")
    print(f"  Files : {file_count}")
    if skipped:
        print(f"  Note  : {skipped} item(s) could not be read and were skipped")

    print("-" * LINE_WIDTH)
    print(f"TOP {TOP_N} LARGEST FILES")
    if not top_files:
        print("  No files found in this folder.")
    for number, (size, filepath) in enumerate(top_files, start=1):
        relative = os.path.relpath(filepath, path)
        print(f"  {number}. {human_size(size):>10}  {relative}")

    print("=" * LINE_WIDTH)


def write_log(timestamp, free_percent, total_size):
    """Append exactly one summary line to the log file."""
    line = (f"{timestamp} | Free disk: {free_percent:.1f}% | "
            f"Folder size: {human_size(total_size)}\n")
    try:
        # 'a' = append, so old lines are never deleted
        with open(LOG_FILE, "a", encoding="utf-8") as log:
            log.write(line)
    except OSError as error:
        print(f"Could not write the log file: {error}")
    else:
        print(f"Summary saved to: {LOG_FILE}")


def main():
    """Run all the checks, print the report and save the summary."""
    # Avoid crashes on file names the terminal cannot display
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")

    path = ask_folder()
    print("Scanning... large folders may take a while.")

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    try:
        disk = disk_usage(path)
    except OSError as error:
        print(f"Sorry, the disk could not be read: {error}")
        return

    # Scan only once and reuse the result for both checks
    files, skipped = scan_files(path)
    total_size = folder_size(path, files)
    top_files = largest_files(path, TOP_N, files)

    print_report(path, timestamp, disk, total_size, top_files,
                 len(files), skipped)

    total, _used, free = disk
    free_percent = free / total * 100 if total else 0.0
    write_log(timestamp, free_percent, total_size)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nStopped by user. Goodbye!")