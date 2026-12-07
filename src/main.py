
from validation import validate_recovery
from remediation import remediate
from ai_diagnosis import diagnose_failure
from report_generator import generate_report
from audit_logger import initialize_database, save_audit_record
from pathlib import Path
import yaml
from log_analyzer import analyze_log


def main():
    print("\n===== SELF-HEALING CI/CD OPERATIONS =====")

    # Initialize database safely
    audit_available = True

    try:
        initialize_database()
        print("Audit database initialized successfully.")
    except (RuntimeError, OSError) as error:
        audit_available = False
        print(f"WARNING: Audit database unavailable: {error}")

    log_folder = Path("sample_logs")
    runbook_file = Path("runbooks/common_failures.yaml")

    # Load runbooks safely
    runbooks = {"failures": {}}

    try:
        with open(runbook_file, "r", encoding="utf-8") as file:
            loaded_runbooks = yaml.safe_load(file)

        if isinstance(loaded_runbooks, dict) and isinstance(
            loaded_runbooks.get("failures"), dict
        ):
            runbooks = loaded_runbooks
        else:
            print("WARNING: Runbook file has an invalid structure.")

    except (OSError, yaml.YAMLError) as error:
        print(f"WARNING: Could not load runbooks: {error}")
        print("All failures will require manual investigation.")

    report_results = []

    # Check sample log folder
    if not log_folder.exists() or not log_folder.is_dir():
        print("ERROR: Sample log folder is missing.")
    else:
        log_files = sorted(log_folder.glob("*.log"))

        if not log_files:
            print("WARNING: No log files found.")

        for log_file in log_files:
            print(f"\nAnalysing file: {log_file.name}")

            try:
                log_text = log_file.read_text(encoding="utf-8")
                result = analyze_log(log_text)

                print(f"Failure Type    : {result['failure_type']}")
                print(f"Reason          : {result['reason']}")

                diagnosis = diagnose_failure(
                    log_text,
                    result["failure_type"]
                )

                print("\n===== SIMULATED AI ROOT CAUSE DIAGNOSIS =====")
                print(f"Root Cause      : {diagnosis['root_cause']}")
                print(f"Impact          : {diagnosis['impact']}")
                print(f"Recommendation  : {diagnosis['recommendation']}")
                print(f"Confidence       : {diagnosis['confidence']}")

                runbook = runbooks["failures"].get(
                    result["failure_type"]
                )

                severity = None
                recommended_action = None
                remediation_status = "MANUAL_INVESTIGATION"
                validation_status = "NOT_RUN"

                if isinstance(runbook, dict):
                    severity = runbook.get("severity")
                    recommended_action = runbook.get(
                        "recommended_action"
                    )

                    print(f"Severity        : {severity}")
                    print(f"Recommended Action: {recommended_action}")

                    steps = runbook.get("steps", [])

                    if isinstance(steps, list):
                        print("Recovery Steps:")
                        for step in steps:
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
                    print("No valid matching runbook found.")
                    print("Manual investigation required.")

                record = {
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
                }

            except Exception as error:
                print(f"ERROR processing {log_file.name}: {error}")

                record = {
                    "log_file": log_file.name,
                    "failure_type": "PROCESSING_ERROR",
                    "reason": str(error),
                    "root_cause": "Log processing failed",
                    "impact": "Unknown",
                    "diagnosis_recommendation": "Manual investigation required",
                    "confidence": "Low",
                    "severity": None,
                    "recommended_action": None,
                    "remediation_status": "MANUAL_INVESTIGATION",
                    "validation_status": "NOT_RUN"
                }

            report_results.append(record)

            # Save audit record without interrupting other logs
            if audit_available:
                try:
                    save_audit_record(record)
                except RuntimeError as error:
                    audit_available = False
                    print(f"WARNING: Audit logging disabled: {error}")

            print("-" * 45)

    # Generate JSON report independently of audit logging
    try:
        report_path = generate_report(
            report_results,
            "reports/execution_report.json"
        )
        print(f"\nExecution report saved to: {report_path}")

    except (OSError, TypeError, ValueError) as error:
        print(f"ERROR: Could not generate execution report: {error}")

    print("\n===== EXECUTION COMPLETED =====")


if __name__ == "__main__":
    main()
