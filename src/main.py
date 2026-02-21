import os
from  logger import setup_logger
from  loader import load_csv
from  engine import run_rules
from  reporter import generate_report

def main():
    logger = setup_logger()
    logger.info("job started")

    input_path = "data/raw/input.csv"

    if not os.path.exists(input_path):
        logger.error("input file not found")
        raise FileNotFoundError("input file missing")

    df = load_csv(input_path)
    total_rows = len(df)

    logger.info(f"loaded {total_rows} rows")

    results, rejected = run_rules(df)

    report = generate_report(results, total_rows)

    logger.info(f"rules executed: {report['rules_executed']}")
    logger.info(f"failed rules: {report['failed_rules']}")

    logger.info("job finished")

if __name__ == "__main__":
    main()