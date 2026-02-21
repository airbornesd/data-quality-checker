RULES = [
    {
        "name": "no_null_user_id",
        "column": "user_id",
        "type": "not_null",
        "severity": "critical"
    },
    {
        "name": "amount_positive",
        "column": "amount",
        "type": "positive",
        "severity": "critical"
    },
    {
        "name": "no_duplicate_user_id",
        "column": "user_id",
        "type": "no_duplicate",
        "severity": "warning"
    }
]