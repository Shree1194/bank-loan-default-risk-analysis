"""Project configuration."""

from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_RAW_DIR = ROOT_DIR / "data" / "raw"
DATA_CLEANED_DIR = ROOT_DIR / "data" / "cleaned"
IMAGE_DIR = ROOT_DIR / "images"
MODEL_DIR = ROOT_DIR / "models"
REPORT_DIR = ROOT_DIR / "reports"

RAW_DATA_FILE = DATA_RAW_DIR / "loan_applications.csv"
CLEANED_DATA_FILE = DATA_CLEANED_DIR / "loan_applications_cleaned.csv"
FEATURE_DATA_FILE = DATA_CLEANED_DIR / "loan_applications_features.csv"
SCORECARD_FILE = DATA_CLEANED_DIR / "loan_risk_scorecard.csv"

RANDOM_STATE = 42
TARGET = "default_flag"

