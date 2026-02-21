import json
import os

def generate_report(results, total_rows):
    failed_rules = [r for r in results if r["violations"] > 0]
    pass_percentage = (
        (total_rows - sum(r["violations"] for r in results)) / total_rows
        if total_rows > 0 else 0
    )

    report = {
        "total_rows": total_rows,
        "rules_executed": len(results),
        "failed_rules": len(failed_rules),
        "details": results,
        "pass_percentage": pass_percentage
    }

    os.makedirs("data/reports", exist_ok=True)

    with open("data/reports/quality_report.json", "w") as f:
        json.dump(report, f, indent=4)

    return report