from __future__ import annotations

import pandas as pd


def validate_ranges(df: pd.DataFrame, rules: dict) -> pd.DataFrame:
    """Return only rows that pass configured numeric validation rules."""
    validated = df.copy()

    validated = validated[
        validated["pressure_psi"].between(
            rules["min_pressure_psi"],
            rules["max_pressure_psi"],
            inclusive="both",
        )
    ]

    validated = validated[
        validated["temperature_c"].between(
            rules["min_temperature_c"],
            rules["max_temperature_c"],
            inclusive="both",
        )
    ]

    validated = validated[
        validated["depth_m"].between(
            rules["min_depth_m"],
            rules["max_depth_m"],
            inclusive="both",
        )
    ]

    return validated
