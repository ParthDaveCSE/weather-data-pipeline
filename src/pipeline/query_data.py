import pandas as pd
import sqlite3


def explore_data(db_path):
    """
    Performs basic data exploration to identify data quality issues.
    """

    conn = sqlite3.connect(db_path)

    query = """
    SELECT *
    FROM weather_data
    WHERE temperature IS NOT NULL
    LIMIT 100;
    """

    df = pd.read_sql(query, conn)
    conn.close()

    print("\n=== HEAD ===\n")
    print(df.head())

    print("\n=== INFO ===\n")
    print(df.info())

    print("\n=== SAMPLE TEMPERATURE VALUES ===\n")
    print(df["temperature"].head(20))

    print("\n=== UNIQUE TEMPERATURE VALUES ===\n")
    print(df["temperature"].unique())

    print("\n=== COUNT OF 'missing' ===")
    print((df["temperature"] == "missing").sum())

    print("\n=== COUNT OF VALUES CONTAINING 'C' ===")
    print(df["temperature"].str.contains("C", na=False).sum())

    print("\n=== DATA TYPE OF TEMPERATURE ===")
    print(df["temperature"].dtype)

    print("\n=== DESCRIBE ===\n")
    print(df.describe())

    print("\n=== MISSING VALUES ===\n")
    print(df.isnull().sum())

    print("\n=== DATA TYPES ===\n")
    print(df.dtypes)

    # Key observations:
    # - Temperature is stored as string (should be numeric)
    # - Contains 'C' suffix → inconsistent format
    # - Contains 'missing' → invalid values
    # - Contains null values
    # - Mixed data types break numerical operations


if __name__ == "__main__":
    explore_data("weather.db")