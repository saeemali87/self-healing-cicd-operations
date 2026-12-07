
import sqlite3
from pathlib import Path


def initialize_database(database_file="audit.db"):
    database_path = Path(database_file)
    database_path.parent.mkdir(parents=True, exist_ok=True)

    try:
        connection = sqlite3.connect(database_path)

        try:
            cursor = connection.cursor()

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS execution_audit (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    log_file TEXT NOT NULL,
                    failure_type TEXT NOT NULL,
                    root_cause TEXT,
                    severity TEXT,
                    recommended_action TEXT,
                    remediation_status TEXT,
                    validation_status TEXT,
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP
                )
            """)

            connection.commit()

        finally:
            connection.close()

    except sqlite3.Error as error:
        raise RuntimeError(
            f"Database initialization failed: {error}"
        ) from error


def save_audit_record(record, database_file="audit.db"):
    try:
        connection = sqlite3.connect(database_file)

        try:
            cursor = connection.cursor()

            cursor.execute("""
                INSERT INTO execution_audit (
                    log_file,
                    failure_type,
                    root_cause,
                    severity,
                    recommended_action,
                    remediation_status,
                    validation_status
                )
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                record["log_file"],
                record["failure_type"],
                record["root_cause"],
                record["severity"],
                record["recommended_action"],
                record["remediation_status"],
                record["validation_status"]
            ))

            connection.commit()

        finally:
            connection.close()

    except (sqlite3.Error, KeyError) as error:
        raise RuntimeError(
            f"Audit record could not be saved: {error}"
        ) from error
