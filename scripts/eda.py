"""Explore the loan approval training data.

Reads the training data and saves exploratory
summary tables.
"""

import os
import sys
import click
import pandas as pd


sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from src.summarize_column_info import summarize_column_info

@click.command()
@click.option(
    "--training-data",
    type=click.Path(exists=True, dir_okay=False),
    required=True,
    help="Path to the training data (.csv).",
)
@click.option(
    "--table-to",
    type=click.Path(file_okay=False),
    required=True,
    help="Folder to save the summary tables in.",
)
def main(training_data, table_to):
    """Explore the loan approval training data."""

    # Read training data
    train = pd.read_csv(training_data)

    # Create output folder
    os.makedirs(table_to, exist_ok=True)

    # Info statistics
    info_statistics = summarize_column_info(train)

    info_statistics.to_csv(
        os.path.join(table_to, "info_statistics.csv"),
        index_label="column"
    )

    # Summary statistics
    train.describe().to_csv(
        os.path.join(table_to, "summary_statistics.csv")
    )

    # Missing values
    train.isna().sum().to_csv(
        os.path.join(table_to, "missing_values.csv"),
        header=["missing_count"]
    )

    # First five observations
    train.head().to_csv(
        os.path.join(table_to, "sample_observations.csv"),
        index=False
    )


if __name__ == "__main__":
    main()