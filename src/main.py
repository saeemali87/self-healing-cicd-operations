from validation import validate_recovery
from remediation import remediate
from ai_diagnosis import diagnose_failure
from pathlib import Path
import yaml
from log_analyzer import analyze_log


def main():
    log_folder = Path("sample_logs")
    runbook_file = Path("runbooks/common_failures.yaml")

    with open(runbook_file, "r", encoding="utf-8") as file:
        runbooks = yaml.safe_load(file)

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

        if runbook:
            print(f"Severity        : {runbook['severity']}")
            print(f"Recommended Action: {runbook['recommended_action']}")
            print("Recovery Steps:")

            for step in runbook["steps"]:
                print(f"  - {step}")
            remediation_status = remediate(result["failure_type"], runbook)
            validate_recovery(result["failure_type"], remediation_status)
        else:
            print("No matching runbook found.")
            print("Manual investigation required.")

        print("-" * 45)


if __name__ == "__main__":
    main()