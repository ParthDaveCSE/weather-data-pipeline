import pandas as pd
import sqlite3
import os


def load_to_db(csv_path, db_path, table_name="weather_data"):
    """
    Loads raw CSV data into a SQLite database table.
    """

    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"CSV file not found: {csv_path}")

    df = pd.read_csv(csv_path)

    conn = sqlite3.connect(db_path)
    df.to_sql(table_name, conn, if_exists="replace", index=False)
    conn.close()

    print(f"Data loaded into database: {db_path} (table: {table_name})")


if __name__ == "__main__":
    csv_path = "data/raw/weather.csv"
    db_path = "weather.db"

    load_to_db(csv_path, db_path)