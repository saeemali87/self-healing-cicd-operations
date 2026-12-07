
import pytest
import sys
import sqlite3
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from audit_logger import initialize_database, save_audit_record


def test_database_and_table_are_created(tmp_path):
    database_file = tmp_path / "test_audit.db"

    initialize_database(database_file)

    assert database_file.exists()

    connection = sqlite3.connect(database_file)
    result = connection.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name='execution_audit'"
    ).fetchone()
    connection.close()

    assert result is not None


def test_audit_record_is_saved(tmp_path):
    database_file = tmp_path / "test_audit.db"

    initialize_database(database_file)

    record = {
        "log_file": "timeout_error.log",
        "failure_type": "TIMEOUT",
        "root_cause": "Server did not respond",
        "severity": "medium",
        "recommended_action": "retry",
        "remediation_status": "SUCCESS",
        "validation_status": "RECOVERED"
    }

    save_audit_record(record, database_file)

    connection = sqlite3.connect(database_file)
    result = connection.execute(
        "SELECT log_file, failure_type, remediation_status, validation_status "
        "FROM execution_audit"
    ).fetchone()
    connection.close()

    assert result == (
        "timeout_error.log",
        "TIMEOUT",
        "SUCCESS",
        "RECOVERED"
    )


def test_database_initialization_failure_raises_clear_error(tmp_path):
    invalid_path = tmp_path / "audit_directory.db"
    invalid_path.mkdir()

    with pytest.raises(RuntimeError, match="Database initialization failed"):
        initialize_database(invalid_path)



def test_missing_audit_table_raises_clear_error(tmp_path):
    database_file = tmp_path / "empty.db"

    with pytest.raises(RuntimeError, match="Audit record could not be saved"):
        save_audit_record({
            "log_file": "test.log",
            "failure_type": "TIMEOUT",
            "root_cause": "Server timeout",
            "severity": "medium",
            "recommended_action": "retry",
            "remediation_status": "SUCCESS",
            "validation_status": "RECOVERED"
        }, database_file)
