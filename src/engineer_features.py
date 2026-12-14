import numpy as np
import pandas as pd


def engineer_features(data_frame):
    """
    Clean the loan data and add the engineered features.

    Parameters
    ----------
    data_frame : pandas.DataFrame
        The loan data. Must have the columns Dependents, Credit_History,
        ApplicantIncome, CoapplicantIncome and LoanAmount.

    Returns
    -------
    pandas.DataFrame
        A copy of the input DataFrame where:
        - Dependents "3+" is recoded as 3 and the column is numeric
        - Credit_History is recoded to Good, Bad or Unknown (if missing)
        - TotalIncome is the applicant plus co-applicant income
        - LoanToIncome is the loan amount divided by total income
          (missing when total income is 0)

    Raises
    ------
    TypeError
        If data_frame is not a pandas DataFrame.
    ValueError
        If data_frame is missing one of the required columns.

    """

    if not isinstance(data_frame, pd.DataFrame):
        raise TypeError("data_frame must be a pandas DataFrame.")

    required_columns = [
        "Dependents",
        "Credit_History",
        "ApplicantIncome",
        "CoapplicantIncome",
        "LoanAmount",
    ]
    missing_columns = [col for col in required_columns if col not in data_frame]
    if missing_columns:
        raise ValueError(f"data_frame is missing the columns: {missing_columns}")

    df = data_frame.copy()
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
