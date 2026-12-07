import json
from datetime import datetime
from pathlib import Path


def generate_report(results, output_file):
    report = {
        "project": "Self-Healing CI/CD Operations",
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "total_logs_analyzed": len(results),
        "results": results
    }

    output_path = Path(output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    return output_path