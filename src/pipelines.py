from sklearn.dummy import DummyClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import FunctionTransformer, RobustScaler

from .preprocessing import apply_log_transformation


def create_dummy_pipeline():
    dummy_clf = DummyClassifier(strategy="prior")

    return Pipeline([
        ("classifier", dummy_clf)
    ])


def create_pipeline(classifier, apply_logs=True, apply_scaling=True):

    if apply_logs:
        log_transform = FunctionTransformer(
            apply_log_transformation,
            validate=False
        )
    else:
        log_transform = "passthrough"

    if apply_scaling:
        scaler = RobustScaler()
    else:
        scaler = "passthrough"

    return Pipeline([
        ("log_transform", log_transform),
        ("scaler", scaler),
        ("classifier", classifier)
    ])