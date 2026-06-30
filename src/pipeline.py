"""Run the full bank loan default risk project pipeline."""

from __future__ import annotations

import logging

import pandas as pd

from src.cleaning import clean_loan_data
from src.config import CLEANED_DATA_FILE, FEATURE_DATA_FILE, RAW_DATA_FILE, REPORT_DIR, SCORECARD_FILE
from src.data_generator import ensure_raw_data
from src.eda import generate_visualizations
from src.features import add_features
from src.modeling import train_models
from src.scorecard import build_scorecard
from src.statistics_analysis import run_statistical_analysis

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
LOGGER = logging.getLogger(__name__)


def main() -> None:
    """Execute ingestion, cleaning, EDA, statistics, ML, and exports."""
    ensure_raw_data()
    raw = pd.read_csv(RAW_DATA_FILE)
    cleaned = clean_loan_data(raw)
    featured = add_features(cleaned)
    scored = build_scorecard(featured)

    CLEANED_DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    cleaned.to_csv(CLEANED_DATA_FILE, index=False)
    scored.to_csv(FEATURE_DATA_FILE, index=False)
    scored.to_csv(SCORECARD_FILE, index=False)

    generate_visualizations(scored)
    stats = run_statistical_analysis(scored)
    model_results = train_models(scored)

    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    with pd.ExcelWriter(REPORT_DIR / "bank_loan_risk_analysis_outputs.xlsx") as writer:
        scored.head(1000).to_excel(writer, sheet_name="Sample Scored Loans", index=False)
        model_results.to_excel(writer, sheet_name="Model Comparison", index=False)
        for name, table in stats.items():
            table.to_excel(writer, sheet_name=name[:31], index=True)

    LOGGER.info("Pipeline complete. Cleaned data, reports, charts, and model artifacts are ready.")


if __name__ == "__main__":
    main()
