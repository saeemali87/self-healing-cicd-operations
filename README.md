# Self-Healing CI/CD Operations

## Project Overview

Self-Healing CI/CD Operations is a Python-based prototype designed to analyse CI/CD pipeline failures, identify their possible causes, consult predefined recovery runbooks, and recommend controlled remediation actions.

The project demonstrates how automation can help reduce manual troubleshooting while keeping sensitive recovery operations under human approval.

## Current Implementation


## Current Implementation

- Python-based CI/CD log analyser
- Detection of five failure categories:
  - Timeout errors
  - Permission errors
  - Dependency errors
  - Disk-space errors
  - Unknown errors
- Simulated root-cause diagnosis
- YAML-based recovery runbooks
- Failure severity classification
- Controlled remediation simulation
- Human approval for sensitive actions
- Post-remediation validation simulation
- Automated JSON execution reports
  - Log filename and detected failure type
  - Root-cause diagnosis and impact
  - Severity and recommended remediation
  - Remediation and validation status
- Automated testing using pytest (14 tests passing)
- SQLite-based audit logging
  - Persistent storage of execution records
  - Records failure details, root cause and severity
  - Tracks remediation and validation status
- Automated SQLite database and record-storage tests
- Automated testing using pytest (16 tests passing)

## How It Works

1. **Log Analysis:** Reads sample CI/CD logs and identifies failure patterns.
2. **Failure Classification:** Assigns a failure category.
3. **Root-Cause Diagnosis:** Generates a simulated diagnosis, impact assessment, and recommendation.
4. **Runbook Lookup:** Retrieves relevant recovery instructions from YAML files.
5. **Remediation Decision:** Selects an approved recovery action.
6. **Safety Control:** Requires human approval for sensitive actions instead of executing them automatically.
7. **Post-Remediation Validation:** Checks the simulated remediation result and reports whether the pipeline has recovered, is awaiting approval, or needs manual investigation.

## Technologies Used

- Python
- YAML
- PyYAML
- pytest
- Git
- VS Code

## Tested Scenarios

| Scenario | Expected Behaviour |
|---|---|
| Timeout error | Controlled retry simulation |
| Permission error | Human approval required |
| Dependency error | Failure correctly identified |
| Disk-space error | Human approval required |
| Unknown error | Manual investigation |
 
## Automated Testing

The project currently includes **9 automated tests**:

- 5 log-analysis tests
- 4 remediation tests
- 3 post-remediation validation tests

Latest test result: **9 passed**

Run tests using:

```powershell
python -m pytest -v
```

## How to Run

Activate the virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Run the application:

```powershell
python src\main.py
```


## Current Project Status

The core prototype is implemented and tested.

The current diagnosis module uses predefined Python rules and simulated responses. It does not yet connect to a live AI model or execute actual infrastructure changes.

## Future Enhancements

- Integration with an actual AI model for intelligent root-cause analysis
- GitHub Actions / Jenkins integration
- Real-time CI/CD log ingestion
- Enhanced approval workflows
- Controlled remediation in a test environment
- Post-remediation validation and recovery reporting

## Project Objective

To demonstrate a practical approach to intelligent CI/CD failure analysis and safe, controlled remediation using automation and AI-assisted operations.
