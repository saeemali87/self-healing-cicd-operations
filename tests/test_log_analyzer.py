import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from log_analyzer import analyze_log


def test_timeout_error():
    result = analyze_log("Connection timed out")
    assert result["failure_type"] == "TIMEOUT"


def test_permission_error():
    result = analyze_log("Permission denied")
    assert result["failure_type"] == "PERMISSION_ERROR"


def test_dependency_error():
    result = analyze_log("ModuleNotFoundError: No module named requests")
    assert result["failure_type"] == "DEPENDENCY_ERROR"


def test_disk_space_error():
    result = analyze_log("No space left on device")
    assert result["failure_type"] == "DISK_SPACE_ERROR"


def test_unknown_error():
    result = analyze_log("Something unexpected happened")
    assert result["failure_type"] == "UNKNOWN"