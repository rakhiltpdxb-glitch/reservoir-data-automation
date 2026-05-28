from __future__ import annotations

from pathlib import Path
import logging

import pandas as pd
import yaml

from .validators import validate_ranges
from .report import build_summary, write_summary

logger = logging.getLogger(__name__)

COLUMN_MAP = {
    "well name": "well_name",
    "gauge id": "gauge_id",
    "date": "date",
    "time": "time",
    "depth m": "depth_m",
    "pressure psi": "pressure_psi",
    "temperature c": "temperature_c",
    "status": "status",
}

REQUIRED_COLUMNS = {
    "well_name",
    "gauge_id",
    "date",
    "time",
    "depth_m",
    "pressure_psi",
    "temperature_c",
}


def load_config(config_path: str | Path) -> dict:
    with open(config_path, "r", encoding="utf-8") as file:
        return yaml.safe_load(file)


def standardize_columns(df: pd.DataFrame) -> pd.DataFrame:
    standardized = df.copy()
    standardized.columns = [str(col).strip().lower() for col in standardized.columns]
    standardized = standardized.rename(columns=COLUMN_MAP)
    return standardized


def clean_gauge_data(input_file: str | Path, config: dict) -> pd.DataFrame:
    logger.info("Reading raw gauge data from %s", input_file)
    raw_df = pd.read_csv(input_file)
    df = standardize_columns(raw_df)

    missing_columns = REQUIRED_COLUMNS - set(df.columns)
    if missing_columns:
        raise ValueError(f"Missing required columns: {sorted(missing_columns)}")

    df = df.dropna(how="all")
    df["timestamp"] = pd.to_datetime(
        df["date"].astype(str) + " " + df["time"].astype(str),
        errors="coerce",
    )

    numeric_columns = ["depth_m", "pressure_psi", "temperature_c"]
    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    df = df.dropna(subset=["timestamp", *numeric_columns])
    df = df.drop_duplicates(subset=["well_name", "gauge_id", "timestamp"])
    df = validate_ranges(df, config["validation"])

    df = df.sort_values(["well_name", "gauge_id", "timestamp"])
    return df[
        [
            "well_name",
            "gauge_id",
            "timestamp",
            "depth_m",
            "pressure_psi",
            "temperature_c",
            "status",
        ]
    ]


def process_file(input_file: str | Path, config_path: str | Path, output_dir: str | Path) -> dict:
    config = load_config(config_path)
    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)

    raw_count = len(pd.read_csv(input_file))
    cleaned_df = clean_gauge_data(input_file, config)

    csv_path = output / config["output"]["cleaned_csv"]
    excel_path = output / config["output"]["cleaned_excel"]
    summary_path = output / config["output"]["summary_json"]

    cleaned_df.to_csv(csv_path, index=False)
    cleaned_df.to_excel(excel_path, index=False)

    summary = build_summary(raw_count, cleaned_df)
    write_summary(summary, summary_path)

    logger.info("Processing completed. Cleaned rows: %s", len(cleaned_df))

    return {
        "csv": str(csv_path),
        "excel": str(excel_path),
        "summary": str(summary_path),
    }
