import pandas as pd
from sklearn.base import BaseEstimator
from sklearn.base import is_classifier
from sklearn.model_selection import cross_validate

def cross_validate_models(X_train: pd.DataFrame, y_train: pd.DataFrame, models: list[tuple[str, BaseEstimator]], cv: int):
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

    if not isinstance(y_train, pd.DataFrame):
        raise TypeError("y_train must be a pandas DataFrame.")

    if X_train.shape[0] != y_train.shape[0]:
        raise ValueError(f'X_train and y_train row counts do not match: {X_train.shape[0]} != {y_train.shape[0]}')

    if not isinstance(models, list) or all(
        isinstance(model, tuple)
        and len(model) == 2
        and isinstance(model[0], str)
        and is_classifier(model[1])
        for model in models
    ):
        raise ValueError('models is not a list[tuple[str, BaseEstimator]].')

    if any(model[0] is None or not model[0].strip() for model in models):
        raise ValueError('Model names must not be empty.')

    if not isinstance(cv, int) and cv > 1:
        raise TypeError("cv must be an integer greater than 1.")

    for name, pipe in models:
        scores = cross_validate(pipe, X_train, y_train, cv=cv,
                                scoring=["accuracy", "f1", "roc_auc"])
        results[name] = (pd.DataFrame(scores)[["test_accuracy", "test_f1", "test_roc_auc"]]
                            .mean()
                            .rename({"test_accuracy": "Accuracy",
                                    "test_f1": "F1",
                                    "test_roc_auc": "ROC AUC"}))

    return results
