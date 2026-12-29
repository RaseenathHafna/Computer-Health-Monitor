# PySentinel

A Python-based computer health monitoring tool that monitors disk space, folders, files, and website availability.

## Features

### Week 1
- Disk space monitoring
- Folder size calculation
- Largest file identification

### Week 2
- Class-based monitoring system
- JSON configuration
- Coloured console output
- Run history tracking

### Week 3
- Website availability checks
- Website response time monitoring
- Uptime tracking using CSV
- Uptime report generation

### Week 4
- Continuous monitoring with watch mode
- Automatic alerts for repeated failures
- Recovery notifications
- HTML status page
- Automated testing using pytest

## Technologies Used

- Python
- Requests
- Pytest
- OS
- Shutil
- JSON
- CSV
- Datetime
- Argparse
- Webbrowser

## Installation

Install the required dependencies:

    pip install -r requirements.txt

## How to Run

Run all monitoring checks:

    python main.py

Start continuous monitoring:

    python main.py watch --every 60

View failure summary:

    python main.py --summary

View website uptime report:

    python main.py --report

## Configuration

Monitoring settings are managed through `config.json`.

Configuration options include:

- `min_free_percent` – Minimum allowed free disk space.
- `max_folder_mb` – Folder size limit.
- `max_file_mb` – Maximum file size limit.
- `folders` – Directories to monitor.
- `backup_folder` – Backup directory.
- `max_backup_age_days` – Maximum backup age.
- `timeout_seconds` – Website request timeout.
- `slow_ms` – Response time warning limit.
- `sites` – Websites to monitor.

## Alert System

PySentinel generates an alert after two consecutive failures and displays a recovery notification when the check returns to normal.

Alert messages are stored in `alerts.log`.

## Testing

Run the automated test suite using:

    python -m pytest -v

The tests use mocked website requests and do not require real internet requests.

## Screenshots

### Terminal Output

![Terminal Output](screenshots/terminal.png)

### HTML Status Page

![Status Page](screenshots/status.png)