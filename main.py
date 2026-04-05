import subprocess
import logging
from src.pipeline.data_pipeline import run_pipeline


# -----------------------------
# LOGGING SETUP
# -----------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def run_script(script_path):
    try:
        subprocess.run(["python", script_path], check=True)
    except subprocess.CalledProcessError:
        logging.error(f"Failed to run {script_path}")
        raise


def main():
    logging.info("🚀 Starting Weather Data Pipeline...")

    # Step 1: Generate data
    logging.info("📦 Generating dataset...")
    run_script("src/pipeline/generate_dataset.py")

    # Step 2: Load into DB
    logging.info("💾 Loading data into database...")
    run_script("src/pipeline/load_to_db.py")

    # Step 3: Run pipeline
    logging.info("⚙️ Running pipeline...")
    run_pipeline(
        input_db="weather.db",
        output_path="data/processed/final_weather.csv"
    )

    logging.info("✅ Pipeline completed successfully!")


if __name__ == "__main__":
    main()