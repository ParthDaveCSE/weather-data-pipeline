import pandas as pd

def clean_data(df):
    # Create a safe copy to avoid mutating original data
    df_clean = df.copy()

    # Clean temperature column (remove 'C', handle 'missing', convert to numeric)
    df_clean["temperature"] = (
        df_clean["temperature"]
        .astype(str)
        .str.replace("C", "", regex=False)
        .replace("missing", None)
    )

    df_clean["temperature"] = pd.to_numeric(
        df_clean["temperature"],
        errors="coerce"
    )

    # Remove rows with invalid or missing temperature values
    df_clean = df_clean.dropna(subset=["temperature"])

    # Remove duplicate records
    df_clean = df_clean.drop_duplicates()

    return df_clean