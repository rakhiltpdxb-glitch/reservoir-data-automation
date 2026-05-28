from pathlib import Path

import pandas as pd

from src.reservoir_automation.processor import clean_gauge_data, load_config


def test_clean_gauge_data_removes_duplicates_and_invalid_rows():
    config = load_config("config/settings.yaml")
    cleaned = clean_gauge_data("data/raw_gauge_sample.csv", config)

    assert len(cleaned) == 4
    assert cleaned["pressure_psi"].min() > 0
    assert cleaned["timestamp"].is_monotonic_increasing


def test_clean_gauge_data_has_expected_columns():
    config = load_config("config/settings.yaml")
    cleaned = clean_gauge_data("data/raw_gauge_sample.csv", config)

    expected_columns = [
        "well_name",
        "gauge_id",
        "timestamp",
        "depth_m",
        "pressure_psi",
        "temperature_c",
        "status",
    ]

    assert list(cleaned.columns) == expected_columns
