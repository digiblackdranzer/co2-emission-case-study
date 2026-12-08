import numpy as np
import pandas as pd

from co2_case_study.data import TARGET
from co2_case_study.modeling import train_and_evaluate


def test_linear_regression_returns_held_out_metrics():
    rows = 30
    engine_size = np.linspace(1.0, 5.0, rows)
    cylinders = np.resize([4, 6, 8], rows)
    fuel_consumption = np.linspace(5.0, 18.0, rows)
    frame = pd.DataFrame({
        "Engine Size(L)": engine_size,
        "Cylinders": cylinders,
        "Fuel Consumption Comb (L/100 km)": fuel_consumption,
        "Vehicle Class": np.resize(["COMPACT", "SUV", "VAN"], rows),
        "Transmission": np.resize(["A6", "M5"], rows),
        "Fuel Type": np.resize(["X", "Z"], rows),
        TARGET: 80 + 18 * engine_size + 2 * cylinders + 7 * fuel_consumption,
    })

    result = train_and_evaluate(frame)

    assert result["test_rows"] == 6
    assert np.isfinite(result["mae_g_km"])
    assert np.isfinite(result["r2"])
