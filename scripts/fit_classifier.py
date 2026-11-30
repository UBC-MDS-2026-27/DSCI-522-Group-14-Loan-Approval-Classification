"""Fit the home loan prediction classifier.

Reads the training data, preprocesses the data, and saves 
the fitted model with a table of the cross-validation results.
"""

import os
import pickle
import click

# Data Handling
import numpy as np
import pandas as pd

# Preprocessing
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler, FunctionTransformer


# Models & Cross-Validation
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_validate, cross_val_predict

def prepare(df):
    """Runs preprocessing on the raw training and test data

    Parameters
    ----------
    df : pandas.DataFrame
        pandas.DataFrame containing the dataset to run preprocessing
        and feature engineering on.

    Returns
    -------
    pandas.DataFrame
        pandas.DataFrame containing the processed dataset.
    """    
    df = df.copy()
    # dependents 3+ becomes 3 (numeric)
    df['Dependents'] = df['Dependents'].replace("3+", "3").astype(float)

    # credit history: keep missingness as its own category
    df["Credit_History"] = (df["Credit_History"]
                            .map({1.0: "Good", 0.0: "Bad"})
                            .fillna("Unknown"))

    # engineered features
    df["TotalIncome"] = df["ApplicantIncome"] + df["CoapplicantIncome"]
    df["LoanToIncome"] = df["LoanAmount"] / df["TotalIncome"].replace(0, np.nan)
    return df

@click.command()
@click.option(
    "--dataset",
    type=click.Path(exists=True, dir_okay=False),
    required=True,
    help="Path to the dataset (.csv).",
)
@click.option(
    "--model-to",
    type=click.Path(file_okay=False),
    required=True,
    help="Folder to save the fitted model in (created if it doesn't exist).",
)
def main(dataset, model_to):

    # Read dataset
    train = pd.read_csv(dataset)

    # Split dataset into train & test
    train_df, test_df = train_test_split(
        train, test_size=0.2, stratify=train["Loan_Status"], random_state=123
    )

    # Clean, preprocess, and run feature engineering on the training and test data
    train_p = prepare(train_df)
    test_p = prepare(test_df)

    # Save processed data to data/processed/
    train_p.to_csv('data/processed/train_p.csv', index=False)
    test_p.to_csv('data/processed/test_p.csv', index=False)

    # Features and Target
    y_train = (train_p["Loan_Status"] == "Y").astype(int)
    y_test = (test_p["Loan_Status"] == "Y").astype(int)

    skewed_cols = ["ApplicantIncome", "CoapplicantIncome", "TotalIncome",
                "LoanAmount", "LoanToIncome"]
    other_num_cols = ["Loan_Amount_Term", "Dependents"]
    cat_cols = ["Education", "Self_Employed", "Property_Area", "Credit_History"]

    feature_cols = skewed_cols + other_num_cols + cat_cols
    X_train = train_p[feature_cols]
    X_test = test_p[feature_cols]

    # Column Transformers (fit on train)
    skewed_pipe = make_pipeline(
        SimpleImputer(strategy="median"),
        FunctionTransformer(np.log1p, feature_names_out="one-to-one"),
        StandardScaler(),
    )
    other_num_pipe = make_pipeline(
        SimpleImputer(strategy="most_frequent"),
        StandardScaler(),
    )
    cat_pipe = make_pipeline(
        SimpleImputer(strategy="most_frequent"),
        OneHotEncoder(handle_unknown="ignore", drop="if_binary", sparse_output=False),
    )

    preprocess = ColumnTransformer([
        ("skewed", skewed_pipe, skewed_cols),
        ("num", other_num_pipe, other_num_cols),
        ("cat", cat_pipe, cat_cols),
    ])

    # Baseline and logistic regression models, evaluated with stratified 5-fold CV
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=123)

    dummy = Pipeline([
        ("preprocess", preprocess),
        ("clf", DummyClassifier(strategy="most_frequent")),
    ])

    model = Pipeline([
        ("preprocess", preprocess),
        ("clf", LogisticRegression(max_iter=1000)),
    ])

    cv_results = {}
    for name, pipe in [("Baseline (most frequent)", dummy), ("Logistic regression", model)]:
        scores = cross_validate(pipe, X_train, y_train, cv=cv,
                                scoring=["accuracy", "f1", "roc_auc"])
        cv_results[name] = (pd.DataFrame(scores)[["test_accuracy", "test_f1", "test_roc_auc"]]
                            .mean()
                            .rename({"test_accuracy": "Accuracy",
                                    "test_f1": "F1",
                                    "test_roc_auc": "ROC AUC"}))

    # Save cross-validation results to a CSV
    pd.DataFrame(cv_results).T.round(3).to_csv("results/model_cross_val_comparison.csv")

    # Fit the final model
    model.fit(X_train, y_train)

    # Save the logistic regression model refitted to all the training data
    os.makedirs(model_to, exist_ok=True)
    with open(os.path.join(model_to, "home_loan_prediction_classifier.pickle"), "wb") as f:
        pickle.dump(model, f)


if __name__ == "__main__":
    main()
