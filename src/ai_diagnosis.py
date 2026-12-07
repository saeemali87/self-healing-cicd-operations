def diagnose_failure(log_text, failure_type):
    """
    Simulated AI diagnosis.
    This function imitates an AI-generated root-cause analysis.
    """

    if failure_type == "TIMEOUT":
        return {
            "root_cause": "The deployment server did not respond within the expected time.",
            "impact": "The deployment process could not complete.",
            "recommendation": "Verify server availability and network connectivity before retrying.",
            "confidence": "High"
        }

    elif failure_type == "PERMISSION_ERROR":
        return {
            "root_cause": "The deployment process lacks the required access permissions.",
            "impact": "The application package could not be deployed.",
            "recommendation": "Ask an administrator to review service account permissions.",
            "confidence": "High"
        }
    
    elif failure_type == "DISK_SPACE_ERROR":
        return {
            "root_cause": "The system ran out of disk space while writing the application package.",
            "impact": "The build or deployment could not complete.",
            "recommendation": "Check disk usage and safely free up space before retrying.",
            "confidence": "High"
        }

    else:
        return {
            "root_cause": "The failure could not be identified using known patterns.",
            "impact": "The pipeline failed for an unknown reason.",
            "recommendation": "Escalate the issue for manual investigation.",
            "confidence": "Low"
        }