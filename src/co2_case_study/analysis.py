"""Descriptive summaries for vehicle emissions."""

import pandas as pd

from .data import TARGET


def dataset_summary(frame: pd.DataFrame) -> dict[str, float | int]:
    """Return compact, stable headline statistics."""
    emissions = frame[TARGET]
    return {
        "rows": int(len(frame)),
        "columns": int(len(frame.columns)),
        "mean_emissions": float(emissions.mean()),
        "median_emissions": float(emissions.median()),
        "min_emissions": float(emissions.min()),
        "max_emissions": float(emissions.max()),
    }


def missing_values_summary(frame: pd.DataFrame) -> pd.DataFrame:
    """Return missing-value counts and percentages for every column."""
    counts = frame.isna().sum()
    percentages = counts.div(len(frame)).mul(100) if len(frame) else counts.astype(float)
    return pd.DataFrame({"missing_count": counts, "missing_percent": percentages})


def emissions_by_class(frame: pd.DataFrame, min_count: int = 1) -> pd.DataFrame:
    """Return vehicle class means and counts, sorted from lowest to highest."""
    grouped = frame.groupby("Vehicle Class")[TARGET].agg(mean="mean", count="size")
    return grouped[grouped["count"] >= min_count].sort_values("mean")
