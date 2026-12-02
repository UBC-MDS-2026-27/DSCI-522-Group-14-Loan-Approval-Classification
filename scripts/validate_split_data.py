"""Validate the raw loan data, split it, and clean it.

Reads the loan dataset and checks it against the 11 item data validation
checklist with pandera. Splits the data into training and test sets, checks
correlations on the training set only, and saves the processed training
and test sets.

If a check fails, the script stops with an error. Except for the
feature to feature correlation check, which will warn: redundant features
are worth reviewing but are not necessarily wrong.
"""

import os
from pathlib import Path

import click
import numpy as np
import pandas as pd
import pandera.pandas as pa
from sklearn.model_selection import train_test_split

# Numeric features used for the correlation checks (items 10 - 11).
NUMERIC_FEATURES = [
    "ApplicantIncome",
    "CoapplicantIncome",
    "LoanAmount",
    "Loan_Amount_Term",
    "Credit_History",
]
MAX_MISSING = 0.10  # item 4: at most 10% missing values in a column used
MAX_CORR = 0.90  # items 10-11: largest correlation we accept


def max_missing(share=MAX_MISSING):
    """Item 4: at most `share` missing values (ignore_na=False keeps them)."""
    return pa.Check(
        lambda s: s.isna().mean() <= share,
        element_wise=False,
        ignore_na=False,
        error=f"More than {share:.0%} missing values",
    )


def levels(allowed):
    """Item 8: only the allowed levels, and more than one level present."""
    return [
        pa.Check.isin(allowed),
        pa.Check(
            lambda s: s.nunique() > 1,
            element_wise=False,
            error="Only a single category level",
        ),
    ]


# Items 2-9, checked on the raw data before any cleaning.
# Item 2: every column below is required, so a missing column fails;
# strict=True fails on extra columns, ordered=True on the wrong order.
raw_schema = pa.DataFrameSchema(
    {
        # Not used in the analysis: only checked that the column exists
        # (item 2), with no checks on its values.
        "Loan_ID": pa.Column(nullable=True),
        "Gender": pa.Column(nullable=True),
        "Married": pa.Column(nullable=True),
        # Used in the analysis. Item 5: the type; item 4: max_missing().
        # Item 8: category levels.
        "Dependents": pa.Column(
            str, [*levels(["0", "1", "2", "3+"]), max_missing()], nullable=True
        ),
        "Education": pa.Column(
            str, levels(["Graduate", "Not Graduate"]), nullable=False
        ),
        "Self_Employed": pa.Column(
            str, [*levels(["Yes", "No"]), max_missing()], nullable=True
        ),
        # Item 7: ranges, so no outliers or anomalous values.
        "ApplicantIncome": pa.Column(int, pa.Check.between(0, 100_000), nullable=False),
        "CoapplicantIncome": pa.Column(
            float, pa.Check.between(0, 100_000), nullable=False
        ),
        "LoanAmount": pa.Column(
            float, [pa.Check.between(1, 1_000), max_missing()], nullable=True
        ),
        "Loan_Amount_Term": pa.Column(
            float,
            [
                pa.Check.isin([12, 36, 60, 84, 120, 180, 240, 300, 360, 480]),
                max_missing(),
            ],
            nullable=True,
        ),
        "Credit_History": pa.Column(
            float, [*levels([0.0, 1.0]), max_missing()], nullable=True
        ),
        "Property_Area": pa.Column(
            str, levels(["Urban", "Semiurban", "Rural"]), nullable=False
        ),
        # Target. Item 9: the approval rate is in the expected range.
        "Loan_Status": pa.Column(
            str,
            [
                *levels(["Y", "N"]),
                pa.Check(
                    lambda s: 0.50 <= (s == "Y").mean() <= 0.85,
                    element_wise=False,
                    error="Approval rate outside 50%-85%",
                ),
            ],
            nullable=False,
        ),
    },
    checks=[
        # Item 3: no empty observations
        pa.Check(
            lambda df: ~df.isna().all(axis="columns"),
            ignore_na=False,
            error="Empty rows found",
        ),
    ],
    # Item 6: no duplicate observations (same values in every column)
    unique=[
        "Loan_ID",
        "Gender",
        "Married",
        "Dependents",
        "Education",
        "Self_Employed",
        "ApplicantIncome",
        "CoapplicantIncome",
        "LoanAmount",
        "Loan_Amount_Term",
        "Credit_History",
        "Property_Area",
        "Loan_Status",
    ],
    report_duplicates="exclude_first",
    strict=True,
    ordered=True,
)


def max_feature_target_corr(df):
    """Largest absolute correlation between a numeric feature and the target."""
    is_approved = (df["Loan_Status"] == "Y").astype(int)
    return df[NUMERIC_FEATURES].corrwith(is_approved).abs().max()


def max_feature_feature_corr(df):
    """Largest absolute correlation between two different numeric features."""
    corr = df[NUMERIC_FEATURES].corr().abs()
    # set the diagonal (each feature with itself, always 1) to 0
    return (corr - np.eye(len(corr))).max().max()


# Items 10-11, checked on the training data only (no test leakage).
train_schema = pa.DataFrameSchema(
    checks=[
        # Item 10: stop with an error
        pa.Check(
            lambda df: max_feature_target_corr(df) < MAX_CORR,
            error=f"A feature's correlation with the target is {MAX_CORR} or more",
        ),
        # Item 11: warn and continue
        pa.Check(
            lambda df: max_feature_feature_corr(df) < MAX_CORR,
            error=f"Two features have a correlation of {MAX_CORR} or more",
            raise_warning=True,
        ),
    ],
)


def prepare(df):
    """Clean the data and add the engineered features."""
    df = df.copy()
    # dependents 3+ becomes 3 (numeric)
    df["Dependents"] = df["Dependents"].replace("3+", "3").astype(float)
    # credit history: keep missingness as its own category
    df["Credit_History"] = (
        df["Credit_History"].map({1.0: "Good", 0.0: "Bad"}).fillna("Unknown")
    )
    # engineered features
    df["TotalIncome"] = df["ApplicantIncome"] + df["CoapplicantIncome"]
    df["LoanToIncome"] = df["LoanAmount"] / df["TotalIncome"].replace(0, np.nan)
    return df


@click.command()
@click.option(
    "--raw-data",
    type=click.Path(exists=True, dir_okay=False),
    required=True,
    help="Path to the raw loan data (.csv).",
)
@click.option(
    "--data-to",
    type=click.Path(file_okay=False),
    required=True,
    help="Folder to save the processed training and test data in.",
)
@click.option(
    "--seed", type=int, default=123, help="Random seed for the train/test split."
)
def main(raw_data, data_to, seed):
    """Validate, split and clean the raw loan data."""

    # Item 1: correct data file format
    if Path(raw_data).suffix != ".csv":
        raise ValueError(f"Expected a .csv file, got {raw_data}")
    raw = pd.read_csv(raw_data)

    # Items 2-9; lazy= True runs every check, then reports all failures
    raw_schema.validate(raw, lazy=True)

    train_df, test_df = train_test_split(
        raw, test_size=0.2, stratify=raw["Loan_Status"], random_state=seed
    )

    # Items 10-11, training data only
    train_schema.validate(train_df, lazy=True)

    os.makedirs(data_to, exist_ok=True)
    prepare(train_df).to_csv(os.path.join(data_to, "loan_train.csv"), index=False)
    prepare(test_df).to_csv(os.path.join(data_to, "loan_test.csv"), index=False)


if __name__ == "__main__":
    main()