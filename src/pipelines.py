from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import FunctionTransformer, RobustScaler

from .preprocessing import apply_log_transformation


def create_dummy_pipeline():
    dummy_clf = DummyClassifier(strategy="prior")
    return Pipeline([("classifier", dummy_clf)])


def create_logistic_pipeline():
    # Use the same four columns as in the preprocessing notebook.
    log_transform = FunctionTransformer(apply_log_transformation, validate=False)
    scaler = RobustScaler()
    logistic_model = LogisticRegression(solver="lbfgs", max_iter=1000)

    return Pipeline([
        ("log_transform", log_transform),
        ("scaler", scaler),
        ("classifier", logistic_model)
    ])
