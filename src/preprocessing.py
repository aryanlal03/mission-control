import numpy as np
import pandas as pd
from sklearn.preprocessing import RobustScaler

from .config import SELECTED_FEATURES, LOG_TRANSFORM_FEATURES


def separate_complete_observations(dataframe):
    # A missing value outside the 11 features should not exclude a KOI.
    has_missing_features = dataframe[SELECTED_FEATURES].isna().any(axis=1)
    complete_data = dataframe[~has_missing_features].copy()
    incomplete_data = dataframe[has_missing_features].copy()

    return complete_data, incomplete_data


def apply_log_transformation(X):
    X_transformed = X.copy()
    features_to_transform = X[LOG_TRANSFORM_FEATURES]
    X_transformed[LOG_TRANSFORM_FEATURES] = np.log1p(features_to_transform)

    if not np.isfinite(X_transformed.to_numpy()).all():
        raise ValueError("Check the transformed features for missing or infinite values.")

    return X_transformed


def fit_scaler(X):
    scaler = RobustScaler()
    scaler.fit(X)
    return scaler


def scale_features(X, scaler):
    scaled_values = scaler.transform(X)
    if not np.isfinite(scaled_values).all():
        raise ValueError("Check the scaled features for missing or infinite values.")

    # Keep the original row indices so we can match each KOI to its disposition.
    return pd.DataFrame(scaled_values, columns=X.columns, index=X.index)
