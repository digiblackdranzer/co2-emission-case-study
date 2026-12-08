# Vehicle CO₂ Emissions: A Data Driven Case Study

An end-to-end, reproducible analysis of Canadian vehicle fuel consumption ratings. It turns a notebook style exploration into a small Python package with reusable data checks, summary analysis, and a machine learning workflow.

## What stands out

- **7,385 vehicle configurations** and 12 fields, with no missing values in the supplied file.
- Rated emissions range from **96 to 522 g/km**; the dataset median is **246 g/km**.
- Combined fuel consumption is strongly associated with emissions, making it a useful first signal for estimation.
- Average emissions vary substantially by vehicle class: passenger vans average about **397 g/km**, while small station wagons average about **200 g/km**. Class averages are descriptive and do not account for other vehicle differences.

The analysis uses the supplied `CO2_Emissions.csv`. Fuel codes are retained as recorded (`X`, `Z`, `D`, `E`, `N`); their definitions should be verified against the source documentation before interpreting them. The file is commonly circulated as the Canadian Fuel Consumption Ratings dataset. This repository does not claim the records represent all vehicles or real-world driving conditions.

## Project structure

```text
src/co2_case_study/
  data.py       Load and validate the tabular input
  analysis.py   Reusable descriptive summaries
  modeling.py   Train and evaluate a reproducible regression model
  cli.py        Command line entry point
tests/          Deterministic unit tests
```

## Quick start

Requires Python 3.10 or newer.

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
python -m pip install -e '.[dev]'
python -m co2_case_study.cli --data CO2_Emissions.csv
pytest
```

The command prints a compact dataset overview, missing-value counts by column, class summaries, and held-out regression metrics. The linear regression model predicts `CO2 Emissions(g/km)` from engine size, cylinder count, vehicle class, transmission, fuel type, and combined fuel consumption. Numeric features are standardized and categorical features are one-hot encoded in a scikit-learn pipeline. Preprocessing is fitted on the training split only.

## Method and interpretation

The source file is validated for required columns, numeric fields, missing values, and nonnegative emissions. The CLI reports missing-value counts and percentages by column; invalid input errors identify which required columns contain missing values. Descriptive summaries report central tendency and group means. A standardized linear regression model provides an interpretable linear baseline; test-set MAE and R² are reported so prediction quality is evaluated on held-out rows. Results depend on this dataset's rating values and feature selection and should not be interpreted causally.

## Data and attribution

`CO2_Emissions.csv` is included as supplied in the project workspace. The original notebook was not available to this build environment, so the repository documents findings directly reproducible from the included CSV. Add the original dataset attribution/license and a notebook link here if they are available; redistribution terms should be checked before publishing the data publicly.
