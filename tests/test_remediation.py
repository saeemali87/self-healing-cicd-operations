import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from remediation import remediate


def test_timeout_uses_controlled_retry():
    runbook = {"recommended_action": "retry"}
    result = remediate("TIMEOUT", runbook)
    assert result == "SUCCESS"


def test_permission_requires_approval():
    runbook = {"recommended_action": "manual_review"}
    result = remediate("PERMISSION_ERROR", runbook)
    assert result == "APPROVAL_REQUIRED"


def test_disk_space_requires_approval():
    runbook = {"recommended_action": "manual_review"}
    result = remediate("DISK_SPACE_ERROR", runbook)
    assert result == "APPROVAL_REQUIRED"


def test_unknown_action_requires_investigation():
    runbook = {"recommended_action": "unknown"}
    result = remediate("UNKNOWN", runbook)
    assert result == "MANUAL_INVESTIGATION"

def test_invalid_remediation_action_returns_manual_investigation():
    runbook = {
        "recommended_action": "delete_files"
    }

    result = remediate("DISK_SPACE_ERROR", runbook)

    assert result == "MANUAL_INVESTIGATION"


def test_invalid_runbook_returns_manual_investigation():
    result = remediate("TIMEOUT", None)

    assert result == "MANUAL_INVESTIGATION"
