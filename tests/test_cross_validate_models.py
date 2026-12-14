import pandas as pd
import pytest
from sklearn.dummy import DummyClassifier
from src.cross_validate_models import cross_validate_models
from sklearn.datasets import make_classification
from sklearn.model_selection import StratifiedKFold


# Normal Cases
def test_expected_output_columns():
    """Validates that the columns expected from cross_validate_models() are present"""
    X_arr, y_arr = make_classification(random_state=123)

    X = pd.DataFrame(X_arr, columns=[f"feature_{i}" for i in range(X_arr.shape[1])])
    y = pd.Series(y_arr, name="target")

    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=123)
    expected_columns = {"Accuracy", "F1", "ROC AUC"}
    results = cross_validate_models(
        X, y, [("dummy1", DummyClassifier()), ("dummy2", DummyClassifier())], cv
    )

    assert all(set(result.index) == expected_columns for result in results.values())


def test_expected_output_length():
    """Validates that cross_validate_models() returns the expected number of results"""
    X_arr, y_arr = make_classification(random_state=123)

    X = pd.DataFrame(X_arr, columns=[f"feature_{i}" for i in range(X_arr.shape[1])])
    y = pd.Series(y_arr, name="target")

    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=123)
    models = [("dummy1", DummyClassifier()), ("dummy2", DummyClassifier())]
    results = cross_validate_models(X, y, models, cv)

    assert len(results) == len(models)


# Edge Case
def test_single_model_input():
    """Tests cross_validate_models() when only a single model is provided"""
    X_arr, y_arr = make_classification(random_state=123)

    X = pd.DataFrame(X_arr, columns=[f"feature_{i}" for i in range(X_arr.shape[1])])
    y = pd.Series(y_arr, name="target")

    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=123)
    result = cross_validate_models(X, y, [("dummy", DummyClassifier())], cv)

    assert len(result) == 1


# Error Cases
def test_invalid_input():
    """Tests invalid input on all input parameters"""
    X_arr, y_arr = make_classification(random_state=123)

    X = pd.DataFrame(X_arr, columns=[f"feature_{i}" for i in range(X_arr.shape[1])])
    y = pd.Series(y_arr, name="target")

    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=123)

    # X_train input checks
    with pytest.raises(ValueError):
        cross_validate_models(
            X.iloc[:-2],
            y,
            [("dummy1", DummyClassifier()), ("dummy2", DummyClassifier())],
            cv,
        )

    with pytest.raises(TypeError):
        cross_validate_models(
            X.to_dict(),
            y,
            [("dummy1", DummyClassifier()), ("dummy2", DummyClassifier())],
            cv,
        )

    # y_train input checks
    with pytest.raises(ValueError):
        cross_validate_models(
            X,
            y.iloc[:-2],
            [("dummy1", DummyClassifier()), ("dummy2", DummyClassifier())],
            cv,
        )

    with pytest.raises(TypeError):
        cross_validate_models(
            X,
            y.to_dict(),
            [("dummy1", DummyClassifier()), ("dummy2", DummyClassifier())],
            cv,
        )

    # models input checks
    with pytest.raises(ValueError):
        cross_validate_models(
            X, y, [("dummy1", DummyClassifier()), ("", DummyClassifier())], cv
        )

    with pytest.raises(TypeError):
        cross_validate_models(
            X, y, [("dummy1", DummyClassifier()), (None, DummyClassifier())], cv
        )

    with pytest.raises(TypeError):
        cross_validate_models(
            X, y, [("dummy1", DummyClassifier()), ("dummy2", 4233644)], cv
        )

    # CV input checks
    with pytest.raises(TypeError):
        cross_validate_models(
            X, y, [("dummy1", DummyClassifier()), ("dummy2", DummyClassifier())], -8
        )
