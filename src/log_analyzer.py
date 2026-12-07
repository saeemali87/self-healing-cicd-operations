def analyze_log(log_text):
    """
    Analyse a CI/CD log and identify common failure patterns.
    """

    log = log_text.lower()

    if "connection timed out" in log or "timeout" in log:
        return {
            "failure_type": "TIMEOUT",
            "reason": "A connection or operation timed out.",
            "suggested_action": "Check network connectivity and retry."
        }

    if "permission denied" in log or "access denied" in log:
        return {
            "failure_type": "PERMISSION_ERROR",
            "reason": "The process does not have sufficient permissions.",
            "suggested_action": "Check file and service permissions."
        }

    if "out of memory" in log or "memoryerror" in log:
        return {
            "failure_type": "MEMORY_ERROR",
            "reason": "The process ran out of available memory.",
            "suggested_action": "Check memory usage and resource limits."
        }

    if "module not found" in log or "modulenotfounderror" in log:
        return {
            "failure_type": "DEPENDENCY_ERROR",
            "reason": "A required Python module is missing.",
            "suggested_action": "Check and install the required dependency."
        }
    if "no space left on device" in log or "disk full" in log:
        return {
            "failure_type": "DISK_SPACE_ERROR",
            "reason": "The system has insufficient disk space.",
            "suggested_action": "Check disk usage and free up space."
        }

    return {
        "failure_type": "UNKNOWN",
        "reason": "The failure pattern could not be identified.",
        "suggested_action": "Escalate for manual investigation."
    }