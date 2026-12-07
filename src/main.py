
from validation import validate_recovery
from remediation import remediate
from ai_diagnosis import diagnose_failure
from report_generator import generate_report
from audit_logger import initialize_database, save_audit_record
from pathlib import Path
import yaml
from log_analyzer import analyze_log


def main():
    initialize_database()

    log_folder = Path("sample_logs")
    runbook_file = Path("runbooks/common_failures.yaml")

    with open(runbook_file, "r", encoding="utf-8") as file:
        runbooks = yaml.safe_load(file)

    report_results = []

    for log_file in log_folder.glob("*.log"):
        print(f"\nAnalysing file: {log_file.name}")

        log_text = log_file.read_text(encoding="utf-8")
        result = analyze_log(log_text)

        print(f"Failure Type    : {result['failure_type']}")
        print(f"Reason          : {result['reason']}")

        diagnosis = diagnose_failure(
            log_text,
            result["failure_type"]
        )

        print("\n===== AI ROOT CAUSE DIAGNOSIS =====")
        print(f"Root Cause      : {diagnosis['root_cause']}")
        print(f"Impact          : {diagnosis['impact']}")
        print(f"Recommendation  : {diagnosis['recommendation']}")
        print(f"Confidence      : {diagnosis['confidence']}")

        runbook = runbooks["failures"].get(result["failure_type"])

        severity = None
        recommended_action = None
        remediation_status = "MANUAL_INVESTIGATION"
        validation_status = "NOT_RUN"

        if runbook:
            severity = runbook["severity"]
            recommended_action = runbook["recommended_action"]

            print(f"Severity        : {severity}")
            print(f"Recommended Action: {recommended_action}")
            print("Recovery Steps:")

            for step in runbook["steps"]:
                print(f"  - {step}")

            remediation_status = remediate(
                result["failure_type"],
                runbook
            )

            validation_status = validate_recovery(
                result["failure_type"],
                remediation_status
            )
        else:
            print("No matching runbook found.")
            print("Manual investigation required.")

        report_results.append({
            "log_file": log_file.name,
            "failure_type": result["failure_type"],
            "reason": result["reason"],
            "root_cause": diagnosis["root_cause"],
            "impact": diagnosis["impact"],
            "diagnosis_recommendation": diagnosis["recommendation"],
            "confidence": diagnosis["confidence"],
            "severity": severity,
            "recommended_action": recommended_action,
            "remediation_status": remediation_status,
            "validation_status": validation_status
        })
        save_audit_record(report_results[-1])

        print("-" * 45)

    report_path = generate_report(
        report_results,
        "reports/execution_report.json"
    )

    print(f"\nExecution report saved to: {report_path}")


if __name__ == "__main__":
    main()
