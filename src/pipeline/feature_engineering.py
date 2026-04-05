import pandas as pd

def engineer_features(df):
    """
    Generates time-based and lag features for weather data.
    """

    # Create a copy to avoid modifying original data
    df = df.copy()

    # Ensure date column is in datetime format
    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    # Sort data to ensure correct time-series calculations per city
    df = df.sort_values(by=["city", "date"])

    # Time-based features
    df["day_of_week"] = df["date"].dt.dayofweek
    df["month"] = df["date"].dt.month

    # Lag feature: previous day's temperature per city
    df["temp_lag_1"] = df.groupby("city")["temperature"].shift(1)

    # Rolling mean: 3-day moving average per city
    df["temp_ma_3"] = (
        df.groupby("city")["temperature"]
        .rolling(3)
        .mean()
        .reset_index(level=0, drop=True)
    )

    # Remove rows with NaNs introduced by lag/rolling calculations
    df = df.dropna()

    return df