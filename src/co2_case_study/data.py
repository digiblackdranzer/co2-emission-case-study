"""Input loading and validation."""

from pathlib import Path

import pandas as pd

TARGET = "CO2 Emissions(g/km)"
NUMERIC_COLUMNS = [
    "Engine Size(L)",
    "Cylinders",
    "Fuel Consumption City (L/100 km)",
    "Fuel Consumption Hwy (L/100 km)",
    "Fuel Consumption Comb (L/100 km)",
    "Fuel Consumption Comb (mpg)",
    TARGET,
]
REQUIRED_COLUMNS = [
    "Make", "Model", "Vehicle Class", "Engine Size(L)", "Cylinders",
    "Transmission", "Fuel Type", "Fuel Consumption City (L/100 km)",
    "Fuel Consumption Hwy (L/100 km)", "Fuel Consumption Comb (L/100 km)",
    "Fuel Consumption Comb (mpg)", TARGET,
]


def load_data(path: str | Path) -> pd.DataFrame:
    """Load a CSV and reject inputs that cannot support the analysis."""
    frame = pd.read_csv(path)
    missing_columns = sorted(set(REQUIRED_COLUMNS) - set(frame.columns))
    if missing_columns:
        raise ValueError(f"Missing required columns: {', '.join(missing_columns)}")
    if frame.empty:
        raise ValueError("Input CSV contains no records")
    if frame[REQUIRED_COLUMNS].isna().any().any():
        raise ValueError("Input contains missing values in required columns")
    for column in NUMERIC_COLUMNS:
        frame[column] = pd.to_numeric(frame[column], errors="raise")
    if (frame[TARGET] < 0).any():
        raise ValueError("CO2 emissions values must be nonnegative")
    return frame
