import pandas as pd
import numpy as np
import pytest

from src.summarize_column_info import summarize_column_info

# Normal case 1: Complete data
complete_df = pd.DataFrame({
    "Income": [5000, 3000, 4000],
    "Loan": [100, 200, 300]
}, dtype="int64")

# Normal case 2: missing values
missing_df = pd.DataFrame({
    "Income": pd.Series([5000, 3000, 4000], dtype="int64"),
    "Loan": [100, None, 300]
})

# Edge case: empty DataFrame
empty_df = pd.DataFrame({
    "Income": pd.Series(dtype="int64"),
    "Loan": pd.Series(dtype="int64")
})

# Error case: Dictioanry instead of DataFrame
invalid_input = {
    "Income": [5000, 3000]
}

# Expected output for Normal case 1
complete_expected = pd.DataFrame({
    "data_type": [np.dtype("int64"), np.dtype("int64")],
    "non_null_count": [3, 3]
}, index=["Income", "Loan"])

# Expected output for Normal case 2
missing_expected = pd.DataFrame({
    "data_type": [np.dtype("int64"), np.dtype("float64")],
    "non_null_count": [3, 2]
}, index=["Income", "Loan"])

# Expected output for Edge case
empty_expected = pd.DataFrame({
    "data_type": [np.dtype("int64"), np.dtype("int64")],
    "non_null_count": [0, 0]
}, index=["Income", "Loan"])

# Tests
def test_complete_data():
    result = summarize_column_info(complete_df)

    assert isinstance(result, pd.DataFrame)
    assert result.equals(complete_expected)

def test_missing_data():
    result = summarize_column_info(missing_df)

    assert result.equals(missing_expected)

def test_empty_data():
    result = summarize_column_info(empty_df)

    assert result.equals(empty_expected)

def test_invalid_input():
    with pytest.raises(TypeError):
        summarize_column_info(invalid_input)