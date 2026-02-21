```
project structure

data-quality-checker/
│
├── data/
│   ├── raw/
│   │   └── input.csv
│   ├── validated/
│   │   └── clean_output.csv
│   ├── rejected/
│   │   └── rejected_rows.csv
│   └── reports/
│       └── quality_report.json
│
├── config/
│   └── rules_config.py
│
├── src/
│   ├── main.py
│   ├── loader.py
│   ├── engine.py
│   ├── rules.py
│   ├── reporter.py
│   └── logger.py
│
├── logs/
│   └── pipeline.log
│
└── requirements.txt


```
