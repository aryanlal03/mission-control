from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "data" / "cumulative.csv"

TARGET_COLUMN = "koi_disposition"
GROUP_COLUMN = "kepid"
IDENTIFIER_COLUMN = "kepoi_name"

LABEL_MAP = {
    "CONFIRMED": 1,
    "FALSE POSITIVE": 0,
}

EXPECTED_CLASSES = set(LABEL_MAP)

N_SPLITS = 5
RANDOM_STATE = 42
TEST_SIZE = 0.2
VALIDATION_SIZE = 0.2

SELECTED_FEATURES = [
    "koi_depth",
    "koi_prad",
    "koi_impact",
    "koi_model_snr",
    "koi_slogg",
    "koi_teq",
    "koi_steff",
    "koi_srad",
    "koi_insol",
    "koi_duration",
    "koi_period",
]

LOG_TRANSFORM_FEATURES = [
    "koi_prad",
    "koi_insol",
    "koi_impact",
    "koi_srad",
]
