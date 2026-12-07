
import sys
import json
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from report_generator import generate_report


def test_report_file_is_created(tmp_path):
    results = []

    output_file = tmp_path / "execution_report.json"

    generate_report(results, output_file)

    assert output_file.exists()


def test_report_contains_log_results(tmp_path):
    results = [
        {
            "log_file": "timeout_error.log",
            "failure_type": "TIMEOUT",
            "reason": "Connection timed out",
            "root_cause": "Server did not respond",
            "impact": "Deployment failed",
            "diagnosis_recommendation": "Check server",
            "confidence": "High",
            "severity": "medium",
            "recommended_action": "retry",
            "remediation_status": "SUCCESS",
            "validation_status": "RECOVERED"
        }
    ]

    output_file = tmp_path / "execution_report.json"

    generate_report(results, output_file)

    with output_file.open("r", encoding="utf-8") as file:
        report = json.load(file)

    assert report["total_logs_analyzed"] == 1
    assert report["results"][0]["log_file"] == "timeout_error.log"
    assert report["results"][0]["remediation_status"] == "SUCCESS"
    assert report["results"][0]["validation_status"] == "RECOVERED"
