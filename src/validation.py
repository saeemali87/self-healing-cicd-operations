def validate_recovery(failure_type, remediation_status):
    """
    Simulates post-remediation validation.
    Checks whether the pipeline is healthy after remediation.
    """

    print("\n===== POST-REMEDIATION VALIDATION =====")

    if remediation_status == "SUCCESS":
        print(f"Failure Type    : {failure_type}")
        print("Validation      : PASSED")
        print("Pipeline Status : HEALTHY")

        return "RECOVERED"

    elif remediation_status == "APPROVAL_REQUIRED":
        print("Validation      : SKIPPED")
        print("Reason          : Waiting for human approval")

        return "PENDING_APPROVAL"

    else:
        print("Validation      : NOT PASSED")
        print("Pipeline Status : MANUAL INVESTIGATION REQUIRED")

        return "NOT_RECOVERED"