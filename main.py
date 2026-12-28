import logging

from datamedic.ingestion import load_dataset
from datamedic.logger import setup_logger

logger = logging.getLogger(__name__)


def main():
    setup_logger()

    logger.info("DataMedic started")

    try:
        df = load_dataset("data/raw/employees.csv")

        print(df.head())
        print(f"Rows: {df.shape[0]}")
        print(f"Columns: {df.shape[1]}")
        print(f"Missing values: {df.isna().sum().sum()}")

    except (FileNotFoundError, ValueError) as e:
        logger.error("Dataset loading failed: %s", e)

    finally:
        logger.info("DataMedic finished")


if __name__ == "__main__":
    main()