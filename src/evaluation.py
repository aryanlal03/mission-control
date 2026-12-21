import numpy as np
import pandas as pd
from sklearn.base import clone
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    roc_auc_score, average_precision_score, log_loss
)


def evaluate_classifier(y_true, predictions, probabilities):
    # The dummy classifier never predicts a planet, so we report undefined precision as 0.
    return {
        "Accuracy": accuracy_score(y_true, predictions),
        "Precision": precision_score(y_true, predictions, zero_division=0),
        "Recall": recall_score(y_true, predictions, zero_division=0),
        "F1 Score": f1_score(y_true, predictions, zero_division=0),
        "ROC AUC": roc_auc_score(y_true, probabilities),
        "Average Precision": average_precision_score(y_true, probabilities),
        "Log Loss": log_loss(y_true, probabilities, labels=[0, 1])
    }


def evaluate_cross_validation(pipeline, X, y, groups, splits):
    if not X.index.equals(y.index) or not X.index.equals(groups.index):
        raise ValueError("Check that the features, dispositions and stars are in the same order.")
    if groups.isna().any():
        raise ValueError("A host star ID is missing.")

    fold_results = []
    validation_counts = np.zeros(len(X), dtype=int)

    for fold, (train_indices, validation_indices) in enumerate(splits, start=1):
        # The indices are row positions in the complete training data.
        positions = np.concatenate([train_indices, validation_indices])
        if not np.array_equal(np.sort(positions), np.arange(len(X))):
            raise ValueError(f"Fold {fold} has missing, repeated or invalid row positions.")

        train_stars = set(groups.iloc[train_indices])
        validation_stars = set(groups.iloc[validation_indices])
        if train_stars.intersection(validation_stars):
            raise ValueError(f"Fold {fold} contains a star in both sets.")

        X_train = X.iloc[train_indices]
        y_train = y.iloc[train_indices]
        X_validation = X.iloc[validation_indices]
        y_validation = y.iloc[validation_indices]

        if set(y_train) != {0, 1} or set(y_validation) != {0, 1}:
            raise ValueError(f"Check the class labels in fold {fold}.")

        # Start again so the scaler and model only learn from this fold's training rows.
        fold_pipeline = clone(pipeline)
        fold_pipeline.fit(X_train, y_train)

        predictions = fold_pipeline.predict(X_validation)
        planet_probabilities = fold_pipeline.predict_proba(X_validation)[:, 1]

        results = evaluate_classifier(y_validation, predictions, planet_probabilities)
        fold_results.append(results)
        validation_counts[validation_indices] += 1

    if not np.all(validation_counts == 1):
        raise ValueError("Each KOI should appear in validation exactly once.")

    results_df = pd.DataFrame(fold_results)
    results_df.index = range(1, len(fold_results) + 1)
    results_df.index.name = "Fold"
    return results_df
