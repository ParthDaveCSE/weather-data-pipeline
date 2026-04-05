import sqlite3
import pandas as pd
import os
import logging
import argparse

from src.pipeline.clean_data import clean_data
from src.pipeline.feature_engineering import engineer_features


# Ensure logs directory exists
os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def validate_data(df):
    """
    Validates cleaned dataset to ensure data quality and consistency.
    """

    if "temperature" not in df.columns:
        raise ValueError("Missing required column: temperature")

    if df["temperature"].dtype == "object":
        raise ValueError("Temperature must be numeric")

    if df["temperature"].max() > 60:
        raise ValueError("Temperature too high")

    if "humidity" in df.columns and df["humidity"].max() > 100:
        raise ValueError("Invalid humidity values")

    return True


def run_pipeline(input_db, output_path):
    """
    Runs the full ETL pipeline:
    load → clean → validate → feature engineering → save
    """

    if not os.path.exists(input_db):
        raise FileNotFoundError(f"Database not found: {input_db}")

    logging.info("Loading data from database...")
    conn = sqlite3.connect(input_db)
    df = pd.read_sql("SELECT * FROM weather_data", conn)
    conn.close()

    logging.info("Cleaning data...")
    df_clean = clean_data(df)

    logging.info("Validating cleaned data...")
    validate_data(df_clean)

    # Ensure output directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    logging.info("Saving cleaned data...")
    df_clean.to_csv("data/processed/weather_cleaned.csv", index=False)

    logging.info("Engineering features...")
    df_features = engineer_features(df_clean)

    logging.info("Validating feature data...")
    validate_data(df_features)

    logging.info("Saving feature data...")
    df_features.to_csv(output_path, index=False)

    logging.info("Pipeline completed successfully!")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Weather Data Pipeline")

    parser.add_argument(
        "--input",
        required=True,
        help="Path to SQLite database"
    )

    parser.add_argument(
        "--output",
        required=True,
        help="Path to output CSV file"
    )

    args = parser.parse_args()

    run_pipeline(args.input, args.output)