import pandas as pd
from sklearn.model_selection import GroupShuffleSplit

from .config import (
    DATA_PATH, TARGET_COLUMN, GROUP_COLUMN, IDENTIFIER_COLUMN, EXPECTED_CLASSES,
    LABEL_MAP, RANDOM_STATE, TEST_SIZE, SELECTED_FEATURES
)


def load_dataset():
    return pd.read_csv(DATA_PATH)


def verify_data_integrity(dataframe):
    if dataframe[GROUP_COLUMN].isna().any():
        raise ValueError("A KOI is missing its host star ID.")

    koi_names = dataframe[IDENTIFIER_COLUMN]
    if koi_names.isna().any() or not koi_names.is_unique:
        raise ValueError("Check for missing or repeated KOI names.")


def verify_dataset_split(original_df, train_df, test_df):
    train_stars = set(train_df[GROUP_COLUMN])
    test_stars = set(test_df[GROUP_COLUMN])

    if train_stars.intersection(test_stars):
        raise ValueError("The same host star appears in both sets.")

    # Check the KOI names as well as the total number of rows.
    original_names = set(original_df[IDENTIFIER_COLUMN])
    split_names = set(train_df[IDENTIFIER_COLUMN]).union(test_df[IDENTIFIER_COLUMN])

    if len(train_df) + len(test_df) != len(original_df) or split_names != original_names:
        raise ValueError("The KOIs in the two sets do not match the original data.")

    for subset in [train_df, test_df]:
        if set(subset[TARGET_COLUMN]) != EXPECTED_CLASSES:
            raise ValueError("Both sets should contain confirmed KOIs and false positives.")


def group_split(dataframe, test_size=TEST_SIZE, random_state=RANDOM_STATE):
    # Keep all the KOIs for a given star in the same set.
    splitter = GroupShuffleSplit(n_splits=1, test_size=test_size, random_state=random_state)
    groups = dataframe[GROUP_COLUMN]
    train_indices, test_indices = next(splitter.split(dataframe, groups=groups))

    train_df = dataframe.iloc[train_indices].copy()
    test_df = dataframe.iloc[test_indices].copy()
    verify_dataset_split(dataframe, train_df, test_df)

    return train_df, test_df


def split_dataset(dataframe):
    verify_data_integrity(dataframe)

    disposition = dataframe[TARGET_COLUMN]
    labelled_data = dataframe[disposition.isin(EXPECTED_CLASSES)].copy()
    candidate_data = dataframe[disposition == "CANDIDATE"].copy()

    if len(labelled_data) + len(candidate_data) != len(dataframe):
        raise ValueError("Check for missing or unexpected KOI dispositions.")

    train_data, test_data = group_split(labelled_data)
    return train_data, test_data, candidate_data


def get_features_and_target(dataframe):
    X = dataframe[SELECTED_FEATURES].copy()
    y = dataframe[TARGET_COLUMN].map(LABEL_MAP)

    if y.isna().any():
        raise ValueError("Only labelled KOIs can be used here.")
    if not X.index.equals(y.index):
        raise ValueError("The features and dispositions are out of order.")

    return X, y
