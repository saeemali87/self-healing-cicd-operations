import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from validation import validate_recovery


def test_successful_remediation_marks_pipeline_healthy():
    result = validate_recovery("TIMEOUT", "SUCCESS")
    assert result == "RECOVERED"


def test_pending_approval_skips_validation():
    result = validate_recovery("PERMISSION_ERROR", "APPROVAL_REQUIRED")
    assert result == "PENDING_APPROVAL"


def test_failed_remediation_requires_investigation():
    result = validate_recovery("UNKNOWN", "MANUAL_INVESTIGATION")
    assert result == "NOT_RECOVERED"