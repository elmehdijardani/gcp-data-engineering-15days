import pandas as pd
import logging
from datetime import datetime
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

RAW_PATH = Path("data/raw")
PROCESSED_PATH = Path("data/processed")

RAW_PATH.mkdir(parents=True, exist_ok=True)
PROCESSED_PATH.mkdir(parents=True, exist_ok=True)

def main():
    logging.info("Starting data processing")

    url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv"
    df = pd.read_csv(url)

    logging.info(f"Loaded {len(df)} rows")

    df = df.dropna()
    df["ingestion_date"] = datetime.utcnow()

    output_file = PROCESSED_PATH / "tips_clean.parquet"
    df.to_parquet(output_file, index=False)

    logging.info(f"Saved cleaned data to {output_file}")

if __name__ == "__main__":
    main()
