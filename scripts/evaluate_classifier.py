"""Evaluate the home loan approval classifier.

Reads the training and test data and the fitted model.
Evaluates model performance and saves the test scores,
ROC curves, confusion matrix, and model coefficients.
"""

import os
import pickle

import click
import matplotlib.pyplot as plt
import pandas as pd

from sklearn.metrics import (
    accuracy_score,
    f1_score,
    roc_auc_score,
    RocCurveDisplay,
    ConfusionMatrixDisplay,
)
from sklearn.model_selection import (
    StratifiedKFold,
    cross_val_predict,
)


@click.command()
@click.option(
    "--training-data",
    type=click.Path(exists=True, dir_okay=False),
    required=True,
    help="Path to the training data (.csv).",
)
@click.option(
    "--test-data",
    type=click.Path(exists=True, dir_okay=False),
    required=True,
    help="Path to the test data (.csv).",
)
@click.option(
    "--model-from",
    type=click.Path(exists=False, dir_okay=False),
    required=False,
    default=None,
    help="Path to the fitted model (.pickle), if available.",
)
@click.option(
    "--figure-to",
    type=click.Path(file_okay=False),
    required=True,
    help="Folder to save the figures.",
)
@click.option(
    "--table-to",
    type=click.Path(file_okay=False),
    required=True,
    help="Folder to save the tables.",
)
@click.option(
    "--seed",
    type=int,
    default=123,
    help="Random seed for reproducibility.",
)
def main(training_data, test_data, model_from, figure_to, table_to, seed):
    """Evaluate the fitted loan approval classifier."""

    # Read training and test data
    train_p = pd.read_csv(training_data)
    test_p = pd.read_csv(test_data)

    # Load fitted model
    if model_from and os.path.isfile(model_from):
        with open(model_from, "rb") as f:
            model = pickle.load(f)
    else:
        click.echo("No fitted model found. Skipping model evaluation.")
        return

    # Create output folders
    os.makedirs(figure_to, exist_ok=True)
    os.makedirs(table_to, exist_ok=True)

    # Features and target
    y_train = (train_p["Loan_Status"] == "Y").astype(int)
    y_test = (test_p["Loan_Status"] == "Y").astype(int)

    skewed_cols = [
        "ApplicantIncome",
        "CoapplicantIncome",
        "TotalIncome",
        "LoanAmount",
        "LoanToIncome",
    ]

    other_num_cols = ["Loan_Amount_Term", "Dependents"]

    cat_cols = [
        "Education",
        "Self_Employed",
        "Property_Area",
        "Credit_History",
    ]

    feature_cols = skewed_cols + other_num_cols + cat_cols

    X_train = train_p[feature_cols]
    X_test = test_p[feature_cols]

    cv = StratifiedKFold(
        n_splits=5,
        shuffle=True,
        random_state=seed,
    )

    # Test set predictions
    test_pred = model.predict(X_test)
    test_prob = model.predict_proba(X_test)[:, 1]

    # Calculate and save test set scores
    pd.Series(
        {
            "Accuracy": accuracy_score(y_test, test_pred),
            "F1": f1_score(y_test, test_pred),
            "ROC AUC": roc_auc_score(y_test, test_prob),
        }
    ).round(3).to_frame(
        "Logistic regression (test set)"
    ).T.to_csv(
        os.path.join(table_to, "test_scores.csv"),
        index_label="Model",
    )

    # ROC curve
    y_score = cross_val_predict(
        model,
        X_train,
        y_train,
        cv=cv,
        method="predict_proba",
    )[:, 1]

    fig, ax = plt.subplots(figsize=(5, 5))

    RocCurveDisplay.from_predictions(
        y_train,
        y_score,
        name="5-fold CV (train)",
        ax=ax,
    )

    RocCurveDisplay.from_predictions(
        y_test,
        test_prob,
        name="Test set",
        ax=ax,
        plot_chance_level=True,
    )

    ax.set_xlabel("False positive rate")
    ax.set_ylabel("True positive rate")
    plt.title("ROC curve – logistic regression")
    plt.tight_layout()

    plt.savefig(os.path.join(figure_to, "roc_curve.png"))
    plt.close()

    # Confusion matrix
    confusion_matrix_display = ConfusionMatrixDisplay.from_predictions(
        y_test,
        test_pred,
        display_labels=["Rejected", "Approved"],
    )

    pd.DataFrame(
        confusion_matrix_display.confusion_matrix,
        index=["Rejected", "Approved"],
        columns=["Rejected", "Approved"],
    ).to_csv(os.path.join(table_to, "confusion_matrix.csv"))

    plt.title("Confusion matrix – logistic regression (test set)")
    plt.tight_layout()

    plt.savefig(os.path.join(figure_to, "confusion_matrix.png"))
    plt.close()

    # Logistic regression coefficients
    feature_names = model.named_steps[
        "preprocess"
    ].get_feature_names_out()

    coefs = pd.Series(
        model.named_steps["clf"].coef_[0],
        index=feature_names,
    ).sort_values()

    # Make feature names nicer for plotting
    coefs.index = (
        coefs.index
        .str.replace(r"^(skewed|num|cat)__", "", regex=True)
        .str.replace("_", " ")
    )

    coefs.plot.barh(figsize=(6, 5))
    plt.title("Logistic regression coefficients")
    plt.xlabel("Effect on log-odds of approval")
    plt.tight_layout()

    plt.savefig(os.path.join(figure_to, "coefficients.png"))
    plt.close()


if __name__ == "__main__":
    main()