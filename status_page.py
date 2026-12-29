"""Writes the latest results to status.html."""

import os
from datetime import datetime
from html import escape

from config import BASE_DIR

STATUS_FILE = os.path.join(BASE_DIR, "status.html")
COLOURS = {"OK": "#1e8e3e", "WARN": "#b06000", "FAIL": "#d93025"}

PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="refresh" content="{refresh}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>PySentinel Status</title>
<style>
body {{ font-family: Arial, sans-serif; margin: 2rem; }}
table {{ border-collapse: collapse; width: 100%; }}
th, td {{ border: 1px solid #ccc; padding: 8px; text-align: left; }}
td {{ overflow-wrap: anywhere; }}
.badge {{ color: white; padding: 3px 10px; border-radius: 4px; }}
</style>
</head>
<body>
<h1>PySentinel - System Status</h1>
<p>{summary}</p>
<table>
<tr><th>Check</th><th>Status</th><th>Detail</th><th>Last checked</th></tr>
{rows}
</table>
</body>
</html>
"""

ROW = (
    '<tr><td>{name}</td>'
    '<td><span class="badge" style="background:{colour}">{status}</span></td>'
    '<td>{detail}</td><td>{time}</td></tr>'
)


def build_page(results, refresh=60):
    now = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    rows = "\n".join(
        ROW.format(
            name=escape(r["name"]),
            colour=COLOURS[r["status"]],
            status=r["status"],
            detail=escape(r["detail"]),
            time=now
        )
        for r in results
    )

    failed = sum(r["status"] == "FAIL" for r in results)
    summary = f"{len(results)} checks, {failed} failing"

    return PAGE.format(refresh=refresh, summary=summary, rows=rows)


def write_status(results, refresh=60, path=STATUS_FILE):
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(build_page(results, refresh))
    except OSError as error:
        print(f"Could not write status.html: {error}")