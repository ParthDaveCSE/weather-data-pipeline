import pandas as pd
import pytest

from src.pipeline.clean_data import clean_data
from src.pipeline.feature_engineering import engineer_features
from src.pipeline.data_pipeline import validate_data


def test_clean_data():
    df = pd.DataFrame({
        "date": ["2023-01-01", "2023-01-02"],
        "city": ["Delhi", "Mumbai"],
        "temperature": ["25C", "missing"]
    })

    df_clean = clean_data(df)

    # temperature should be numeric
    assert pd.api.types.is_numeric_dtype(df_clean["temperature"])


def test_engineer_features():
    df = pd.DataFrame({
        "date": ["2023-01-01", "2023-01-02", "2023-01-03"],
        "city": ["Delhi", "Delhi", "Delhi"],
        "temperature": [25, 26, 27]
    })

    df_features = engineer_features(df)

    assert "day_of_week" in df_features.columns
    assert "month" in df_features.columns
    assert "temp_lag_1" in df_features.columns


def test_invalid_data():
    df = pd.DataFrame({
        "temperature": [25],
        "humidity": [999],  # invalid
        "rainfall": [5]
    })

    with pytest.raises(ValueError):
        validate_data(df)


def test_missing_temperature_column():
    df = pd.DataFrame({
        "humidity": [50]
    })

    with pytest.raises(ValueError):
        validate_data(df)


def test_empty_dataframe():
    df = pd.DataFrame()

    with pytest.raises(ValueError):
        validate_data(df)