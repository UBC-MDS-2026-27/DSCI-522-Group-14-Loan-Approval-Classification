import pandas as pd
import numpy as np
import pytest

from src.engineer_features import engineer_features

# Normal case 1: complete data
complete_df = pd.DataFrame(
    {
        "Dependents": ["0", "1", "3+"],
        "Credit_History": [1.0, 0.0, 1.0],
        "ApplicantIncome": [5000, 3000, 4000],
        "CoapplicantIncome": [0.0, 1000.0, 2000.0],
        "LoanAmount": [100.0, 200.0, 300.0],
    }
)

# Normal case 2: missing values
missing_df = pd.DataFrame(
    {
        "Dependents": [None, "2"],
        "Credit_History": [np.nan, 0.0],
        "ApplicantIncome": [2500, 6000],
        "CoapplicantIncome": [1500.0, 0.0],
        "LoanAmount": [80.0, np.nan],
    }
)

# Edge case: total income is 0
zero_income_df = pd.DataFrame(
    {
        "Dependents": ["0"],
        "Credit_History": [1.0],
        "ApplicantIncome": [0],
        "CoapplicantIncome": [0.0],
        "LoanAmount": [120.0],
    }
)

# Error case 1: Dictionary instead of DataFrame
invalid_input = {"Dependents": ["0"], "Credit_History": [1.0]}

# Error case 2: LoanAmount column is missing
missing_column_df = complete_df.drop(columns="LoanAmount")

# Expected output for Normal case 1
complete_expected = pd.DataFrame(
    {
        "Dependents": [0.0, 1.0, 3.0],
        "Credit_History": ["Good", "Bad", "Good"],
        "ApplicantIncome": [5000, 3000, 4000],
        "CoapplicantIncome": [0.0, 1000.0, 2000.0],
        "LoanAmount": [100.0, 200.0, 300.0],
        "TotalIncome": [5000.0, 4000.0, 6000.0],
        "LoanToIncome": [0.02, 0.05, 0.05],
    }
)

# Expected output for Normal case 2
missing_expected = pd.DataFrame(
    {
        "Dependents": [np.nan, 2.0],
        "Credit_History": ["Unknown", "Bad"],
        "ApplicantIncome": [2500, 6000],
        "CoapplicantIncome": [1500.0, 0.0],
        "LoanAmount": [80.0, np.nan],
        "TotalIncome": [4000.0, 6000.0],
        "LoanToIncome": [0.02, np.nan],
    }
)


# Tests
def test_complete_data():
    result = engineer_features(complete_df)

    assert isinstance(result, pd.DataFrame)
    pd.testing.assert_frame_equal(result, complete_expected)


def test_missing_data():
    result = engineer_features(missing_df)

    pd.testing.assert_frame_equal(result, missing_expected)


def test_zero_income():
    result = engineer_features(zero_income_df)

    assert result["TotalIncome"][0] == 0
    assert np.isnan(result["LoanToIncome"][0])


def test_invalid_input():
    with pytest.raises(TypeError):
        engineer_features(invalid_input)


def test_missing_column():
    with pytest.raises(ValueError):
        engineer_features(missing_column_df)
