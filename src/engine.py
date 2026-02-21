import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from config.rules_config import RULES
from  rules import RULE_MAP

def run_rules(df):
    results = []
    rejected_rows = []

    for rule in RULES:
        func = RULE_MAP[rule["type"]]
        violations = func(df, rule["column"])

        results.append({
            "rule": rule["name"],
            "severity": rule["severity"],
            "violations": len(violations)
        })

        if len(violations) > 0:
            rejected_rows.append(violations)

    return results, rejected_rows