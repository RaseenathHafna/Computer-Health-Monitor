"""Health checks. Each one returns a dict with name, status and detail."""

import os
import shutil
import time

import requests

from uptime import log_uptime

MB = 1024 * 1024
WARN_AT = 0.8  # warn once 80% of a size limit is used


def list_files(folder):
    """Return (size, path, modified_time) for every readable file."""
    found = []

    for root, dirs, names in os.walk(folder):
        dirs[:] = [d for d in dirs if d not in (".git", "__pycache__")]

        for name in names:
            path = os.path.join(root, name)

            try:
                info = os.stat(path)
            except OSError:
                continue

            found.append((info.st_size, path, info.st_mtime))

    return found


def grade(value, limit):
    if value > limit:
        return "FAIL"

    return "WARN" if value > limit * WARN_AT else "OK"


class Check:
    def __init__(self, name):
        self.name = name

    def result(self, status, detail):
        return {
            "name": self.name,
            "status": status,
            "detail": detail
        }

    def run(self):
        raise NotImplementedError("Every check needs its own run()")


class DiskSpaceCheck(Check):
    def __init__(self, folder, min_free_percent):
        super().__init__("Disk space")
        self.folder = folder
        self.min_free = min_free_percent

    def run(self):
        usage = shutil.disk_usage(self.folder)
        free = usage.free / usage.total * 100

        if free < self.min_free:
            status = "FAIL"
        elif free < self.min_free + 10:
            status = "WARN"
        else:
            status = "OK"

        return self.result(
            status,
            f"{free:.1f}% free (minimum {self.min_free}%)"
        )


class FolderCheck(Check):
    """Shared setup for checks that look inside one folder."""

    def __init__(self, label, folder, limit):
        super().__init__(f"{label} ({os.path.basename(folder)})")
        self.folder = folder
        self.limit = limit

    def run(self):
        if not os.path.isdir(self.folder):
            return self.result("FAIL", f"Folder not found: {self.folder}")

        return self.inspect(list_files(self.folder))


class FolderSizeCheck(FolderCheck):
    def inspect(self, files):
        total = sum(size for size, _, _ in files) / MB
        detail = f"{total:.2f} MB of {self.limit} MB"

        return self.result(
            grade(total, self.limit),
            detail
        )


class LargeFileCheck(FolderCheck):
    def inspect(self, files):
        if not files:
            return self.result("OK", "Folder is empty")

        size, path, _ = max(files)
        size /= MB

        detail = (
            f"{os.path.basename(path)} is {size:.2f} MB "
            f"(limit {self.limit} MB)"
        )

        return self.result(
            grade(size, self.limit),
            detail
        )


class FileAgeCheck(FolderCheck):
    def inspect(self, files):
        cutoff = time.time() - self.limit * 86400

        recent = sum(
            1 for _, _, modified in files
            if modified >= cutoff
        )

        status = "OK" if recent else "WARN"

        return self.result(
            status,
            f"{recent} file(s) newer than {self.limit} days"
        )


class WebsiteCheck(Check):
    def __init__(self, url, timeout=5, slow_ms=1500, expected_word=None):
        super().__init__(url)
        self.url = url
        self.timeout = timeout
        self.slow_ms = slow_ms
        self.expected_word = expected_word

    def run(self):
        code, ms = "", ""
        status = "FAIL"

        try:
            response = requests.get(self.url, timeout=self.timeout)
            code = response.status_code
            ms = round(response.elapsed.total_seconds() * 1000)

            if not 200 <= code < 300:
                detail = f"Bad status code {code}"
            elif self.expected_word and self.expected_word not in response.text:
                detail = f"Word '{self.expected_word}' not found"
            else:
                status = "WARN" if ms > self.slow_ms else "OK"
                detail = f"{code} in {ms} ms"
        except requests.exceptions.Timeout:
            detail = f"No reply within {self.timeout}s"
        except requests.exceptions.ConnectionError:
            detail = "Could not connect"
        except requests.exceptions.RequestException as error:
            detail = f"Request failed: {type(error).__name__}"

        log_uptime(self.url, code, ms, status)
        return self.result(status, detail)