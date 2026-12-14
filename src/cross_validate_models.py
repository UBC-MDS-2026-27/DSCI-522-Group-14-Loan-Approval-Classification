import pandas as pd
from sklearn.base import BaseEstimator
from sklearn.model_selection import cross_validate
from sklearn.model_selection import BaseCrossValidator


def cross_validate_models(
    X_train: pd.DataFrame,
    y_train: pd.DataFrame,
    models: list[tuple[str, BaseEstimator]],
    cv: int,
):
    """Performs cross-validation on a list of models using the provided training features and target
    with accuracy, f1, and ROC AUC as the scoring metrics and returns mean validation scores.

    Parameters
    ----------
    X_train : pd.DataFrame
        DataFrame containing the training features to run cross-validation with
    y_train : pd.DataFrame
        DataFrame containing the training targets to run cross-validation with
    models : list[tuple[str, BaseEstimator]]
        List of Tuples containing the model to cross-validate with and its associated name
    cv : int
        Integer containing the number of folds to use for cross-validation

    Returns
    -------
    dict[str, int]
        Dictionary containing the mean validation scores for each scoring metric
    """
    results = {}

    if not isinstance(X_train, pd.DataFrame):
        raise TypeError("X_train must be a pandas DataFrame.")

    if not isinstance(y_train, pd.Series):
        raise TypeError("y_train must be a pandas Series.")

    if X_train.shape[0] != y_train.shape[0]:
        raise ValueError(
            f"X_train and y_train row counts do not match: {X_train.shape[0]} != {y_train.shape[0]}"
        )

    if not isinstance(models, list):
        raise ValueError("models is not a list[tuple[str, BaseEstimator]].")
    else:
        for model in models:
            if not isinstance(model, tuple) or len(model) != 2:
                raise TypeError(f"{model} is not a tuple[str, BaseEstimator].")
            if not isinstance(model[0], str):
                raise TypeError(f"{model[0]} must be of type str.")
            if not isinstance(model[1], BaseEstimator):
                raise TypeError(f"{model[1]} must be a Classifier.")

    if any(model[0] is None or not model[0].strip() for model in models):
        raise ValueError("Model names must not be empty.")

    if not isinstance(cv, BaseCrossValidator):
        raise TypeError("cv must be of type BaseCrossValidator.")

    for name, pipe in models:
        scores = cross_validate(
            pipe, X_train, y_train, cv=cv, scoring=["accuracy", "f1", "roc_auc"]
        )
        results[name] = (
            pd.DataFrame(scores)[["test_accuracy", "test_f1", "test_roc_auc"]]
            .mean()
            .rename(
                {
                    "test_accuracy": "Accuracy",
                    "test_f1": "F1",
                    "test_roc_auc": "ROC AUC",
                }
            )
        )

    return results
