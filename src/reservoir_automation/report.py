from __future__ import annotations

from datetime import datetime, timezone
import json
from pathlib import Path

import pandas as pd


def build_summary(raw_count: int, cleaned_df: pd.DataFrame) -> dict:
    """Build a structured summary for the processed dataset."""
    return {
        "processed_at_utc": datetime.now(timezone.utc).isoformat(),
        "raw_rows": raw_count,
        "cleaned_rows": int(len(cleaned_df)),
        "removed_rows": int(raw_count - len(cleaned_df)),
        "wells": sorted(cleaned_df["well_name"].dropna().unique().tolist()),
        "min_pressure_psi": float(cleaned_df["pressure_psi"].min()) if not cleaned_df.empty else None,
        "max_pressure_psi": float(cleaned_df["pressure_psi"].max()) if not cleaned_df.empty else None,
        "average_temperature_c": float(cleaned_df["temperature_c"].mean()) if not cleaned_df.empty else None,
    }


def write_summary(summary: dict, output_path: Path) -> None:
    output_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
