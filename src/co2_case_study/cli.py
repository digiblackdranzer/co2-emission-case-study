"""Command line interface for the case study."""

import argparse

from .analysis import dataset_summary, emissions_by_class, missing_values_summary
from .data import load_data
from .modeling import train_and_evaluate


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze vehicle CO2 emissions ratings")
    parser.add_argument("--data", default="CO2_Emissions.csv", help="Path to source CSV")
    args = parser.parse_args()

    frame = load_data(args.data)
    summary = dataset_summary(frame)
    print(f"Rows: {summary['rows']:,} | Columns: {summary['columns']}")
    print("\nMissing values by column:")
    print(missing_values_summary(frame).to_string())
    print("Emissions (g/km): mean {mean_emissions:.1f}, median {median_emissions:.1f}, "
          "range {min_emissions:.0f}–{max_emissions:.0f}".format(**summary))
    print("\nLowest mean emissions by vehicle class:")
    print(emissions_by_class(frame).head(5).round(1).to_string())
    metrics = train_and_evaluate(frame)
    print(f"\nHeld-out model: MAE {metrics['mae_g_km']:.1f} g/km, "
          f"R² {metrics['r2']:.3f} ({metrics['test_rows']:,} test rows)")


if __name__ == "__main__":
    main()
