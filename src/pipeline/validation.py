def validate_data(df):
    # Check if dataframe is empty
    if df.empty:
        raise ValueError("DataFrame is empty")

    # Check temperature column exists
    if "temperature" not in df.columns:
        raise ValueError("Missing required column: temperature")

    # Check temperature is numeric
    if df["temperature"].dtype == "object":
        raise ValueError("Temperature must be numeric")

    # Check humidity range (if exists)
    if "humidity" in df.columns:
        if not df["humidity"].between(0, 100).all():
            raise ValueError("Humidity out of valid range (0–100)")

    # Check rainfall (if exists)
    if "rainfall" in df.columns:
        if not (df["rainfall"] >= 0).all():
            raise ValueError("Negative rainfall detected")

    return True