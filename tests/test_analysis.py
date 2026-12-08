import pandas as pd

from co2_case_study.analysis import (
    dataset_summary,
    emissions_by_class,
    missing_values_summary,
)
from co2_case_study.data import TARGET


def sample_frame():
    return pd.DataFrame({
        TARGET: [100, 200, 300],
        "Vehicle Class": ["COMPACT", "SUV", "COMPACT"],
        "Make": ["A", "B", "C"],
    })


def test_dataset_summary_reports_expected_values():
    result = dataset_summary(sample_frame())
    assert result["rows"] == 3
    assert result["columns"] == 3
    assert result["mean_emissions"] == 200
    assert result["median_emissions"] == 200
    assert result["min_emissions"] == 100
    assert result["max_emissions"] == 300


def test_class_summary_sorts_and_filters_by_sample_count():
    result = emissions_by_class(sample_frame(), min_count=2)
    assert list(result.index) == ["COMPACT"]
    assert result.loc["COMPACT", "mean"] == 200
    assert result.loc["COMPACT", "count"] == 2


def test_missing_values_summary_reports_counts_and_percentages():
    frame = sample_frame()
    frame.loc[1, "Make"] = None

    result = missing_values_summary(frame)

    assert result.loc["Make", "missing_count"] == 1
    assert abs(result.loc["Make", "missing_percent"] - 100 / 3) < 1e-10
    assert result["missing_count"].sum() == 1
