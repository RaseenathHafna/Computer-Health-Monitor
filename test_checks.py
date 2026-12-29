import os
from types import SimpleNamespace

import checks
from alerts import AlertTracker


def test_grade():
    assert checks.grade(5, 10) == "OK"
    assert checks.grade(9, 10) == "WARN"
    assert checks.grade(11, 10) == "FAIL"


def test_list_files(tmp_path):
    file = tmp_path / "sample.txt"
    file.write_text("Hello PySentinel")

    result = checks.list_files(str(tmp_path))

    assert len(result) == 1
    assert result[0][1] == str(file)


def test_folder_size_check():
    check = checks.FolderSizeCheck("Folder size", ".", 10)

    result = check.inspect([
        (1024 * 1024, "test.txt", 100)
    ])

    assert result["status"] == "OK"
    assert result["name"] == "Folder size (.)"


def test_large_file_check():
    check = checks.LargeFileCheck("Large file", ".", 10)

    result = check.inspect([
        (2 * checks.MB, "large.txt", 100)
    ])

    assert result["status"] == "OK"
    assert "large.txt" in result["detail"]


def test_empty_folder():
    check = checks.LargeFileCheck("Large file", ".", 10)

    result = check.inspect([])

    assert result["status"] == "OK"
    assert result["detail"] == "Folder is empty"


def test_missing_folder(tmp_path):
    folder = tmp_path / "missing"

    check = checks.FolderSizeCheck(
        "Folder size", str(folder), 10
    )

    result = check.run()

    assert result["status"] == "FAIL"


def test_disk_space(monkeypatch):
    usage = SimpleNamespace(
        free=50,
        total=100
    )

    monkeypatch.setattr(
        checks.shutil,
        "disk_usage",
        lambda folder: usage
    )

    check = checks.DiskSpaceCheck(".", 10)
    result = check.run()

    assert result["status"] == "OK"
    assert "50.0% free" in result["detail"]


def test_website_check(monkeypatch):
    response = SimpleNamespace(
        status_code=200,
        elapsed=SimpleNamespace(
            total_seconds=lambda: 0.5
        ),
        text="Example Domain"
    )

    monkeypatch.setattr(
        checks.requests,
        "get",
        lambda *args, **kwargs: response
    )

    monkeypatch.setattr(
        checks,
        "log_uptime",
        lambda *args: None
    )

    check = checks.WebsiteCheck(
        "https://example.com",
        expected_word="Example Domain"
    )

    result = check.run()

    assert result["status"] == "OK"
    assert "200" in result["detail"]
    from alerts import AlertTracker


def test_alert_after_two_failures(tmp_path):
    log_file = tmp_path / "alerts.log"
    tracker = AlertTracker(limit=2, log_file=str(log_file))

    result = {
        "name": "Website",
        "status": "FAIL",
        "detail": "Connection failed"
    }

    assert tracker.update(result) is None

    message = tracker.update(result)

    assert message.startswith("ALERT:")
    assert log_file.exists()


def test_recovery_message(tmp_path):
    log_file = tmp_path / "alerts.log"
    tracker = AlertTracker(limit=2, log_file=str(log_file))

    failed = {
        "name": "Website",
        "status": "FAIL",
        "detail": "Connection failed"
    }

    recovered = {
        "name": "Website",
        "status": "OK",
        "detail": "Website is working"
    }

    tracker.update(failed)
    tracker.update(failed)

    message = tracker.update(recovered)

    assert message.startswith("RECOVERED:")