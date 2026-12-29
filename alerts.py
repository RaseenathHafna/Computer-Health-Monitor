"""Raises an alert after repeated failures and reports recovery."""

import os
from datetime import datetime

from config import BASE_DIR

ALERT_FILE = os.path.join(BASE_DIR, "alerts.log")


class AlertTracker:
    def __init__(self, limit=2, log_file=ALERT_FILE):
        self.limit = limit
        self.log_file = log_file
        self.fail_counts = {}  # {check_name: failures in a row}

    def update(self, result):
        """Return an alert or recovery message, or None."""
        name = result["name"]
        count = self.fail_counts.get(name, 0)

        if result["status"] == "FAIL":
            self.fail_counts[name] = count + 1

            # "==" so that one outage gives only one alert
            if count + 1 == self.limit:
                return self.write(
                    f"ALERT: {name} failed {self.limit} times in a row "
                    f"({result['detail']})"
                )
            return None

        self.fail_counts[name] = 0

        if count >= self.limit:
            return self.write(f"RECOVERED: {name} is {result['status']}")
        return None

    def write(self, message):
        now = datetime.now().isoformat(sep=" ", timespec="seconds")

        try:
            with open(self.log_file, "a", encoding="utf-8") as f:
                f.write(f"{now} {message}\n")
        except OSError as error:
            print(f"Could not write alerts.log: {error}")

        return message