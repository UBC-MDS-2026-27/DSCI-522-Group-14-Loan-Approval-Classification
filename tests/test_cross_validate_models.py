import pandas as pd
import pytest
from sklearn.dummy import DummyClassifier
from src.cross_validate_models import cross_validate_models
from sklearn.datasets import make_regression


def test_expected_output_columns():
    """Validates that the columns expected from cross_validate_models() are present"""
    X, y = make_regression()
    expected_columns = ["Accuracy", "F1", "ROC AUC"]
    results = cross_validate_models(X, y, [('dummy1', DummyClassifier()), ('dummy2', DummyClassifier())], 2)

    assert set(results.columns) == set(expected_columns)

def test_expected_output_length():
    """Validates that cross_validate_models() returns the expected number of results"""
    X, y = make_regression()
    models = [('dummy1', DummyClassifier()), ('dummy2', DummyClassifier())]
    results = cross_validate_models(X, y, models, 2)

    assert len(results) == len(models)

# Edge Case
def test_single_model_input():
    """Tests cross_validate_models() when only a single model is provided"""
    X, y = make_regression()
    result = cross_validate_models(X, y, [('dummy', DummyClassifier())], 2)

    assert len(result) == 1

# Error Cases
def test_invalid_input():
    """Tests invalid input on all input parameters"""
    X, y = make_regression()

    # X_train input checks
    with pytest.raises(TypeError):
        cross_validate_models(X.iloc[:-2], y, [('dummy1', DummyClassifier()), ('dummy2', DummyClassifier())], 2)

    with pytest.raises(TypeError):
        cross_validate_models(X.to_dict(), y, [('dummy1', DummyClassifier()), ('dummy2', DummyClassifier())], 2)

    # y_train input checks
    with pytest.raises(TypeError):
        cross_validate_models(X, y.iloc[:-2], [('dummy1', DummyClassifier()), ('dummy2', DummyClassifier())], 2)

    with pytest.raises(TypeError):
        cross_validate_models(X, y.to_dict(), [('dummy1', DummyClassifier()), ('dummy2', DummyClassifier())], 2)

    # models input checks
    with pytest.raises(TypeError):
        cross_validate_models(X, y, [('dummy1', DummyClassifier()), ('', DummyClassifier())], 2)

    with pytest.raises(TypeError):
        cross_validate_models(X, y, [('dummy1', DummyClassifier()), (None, DummyClassifier())], 2)

    with pytest.raises(TypeError):
        cross_validate_models(X, y, [('dummy1', DummyClassifier()), ('dummy2', 23644)], 2)

    # CV input checks
    with pytest.raises(TypeError):
        cross_validate_models(X, y, [('dummy1', DummyClassifier()), ('dummy2', DummyClassifier())], '5')

    with pytest.raises(TypeError):
        cross_validate_models(X, y, [('dummy1', DummyClassifier()), ('dummy2', DummyClassifier())], -8)
