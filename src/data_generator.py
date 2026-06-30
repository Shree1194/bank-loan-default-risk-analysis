"""Generate a realistic loan default dataset when no Kaggle file is present."""

from __future__ import annotations

import logging

import numpy as np
import pandas as pd

from src.config import RAW_DATA_FILE, RANDOM_STATE

LOGGER = logging.getLogger(__name__)


def generate_synthetic_loan_data(n_rows: int = 5000) -> pd.DataFrame:
    """Create a portfolio-like loan dataset for reproducible analysis."""
    rng = np.random.default_rng(RANDOM_STATE)
    application_date = pd.to_datetime("2021-01-01") + pd.to_timedelta(
        rng.integers(0, 1095, n_rows), unit="D"
    )
    income = rng.lognormal(mean=10.8, sigma=0.55, size=n_rows).round(0)
    loan_amount = (income * rng.uniform(0.25, 3.8, n_rows)).round(0)
    credit_score = np.clip(rng.normal(675, 82, n_rows).round(0), 300, 850)
    age = np.clip(rng.normal(39, 11, n_rows).round(0), 18, 75)
    debt_ratio = np.clip(rng.beta(2.2, 5.5, n_rows), 0.02, 0.95)
    credit_history_years = np.clip((age - 18) * rng.uniform(0.05, 0.8, n_rows), 0, 40).round(1)
    previous_defaults = rng.binomial(1, np.clip(0.22 - (credit_score - 300) / 4000, 0.02, 0.35))

    employment_type = rng.choice(
        ["Salaried", "Self-Employed", "Contract", "Unemployed", "Retired"],
        size=n_rows,
        p=[0.55, 0.22, 0.12, 0.06, 0.05],
    )
    loan_purpose = rng.choice(
        ["Home", "Auto", "Education", "Business", "Personal", "Debt Consolidation"],
        size=n_rows,
        p=[0.25, 0.18, 0.12, 0.15, 0.2, 0.1],
    )
    property_area = rng.choice(["Urban", "Semiurban", "Rural"], size=n_rows, p=[0.48, 0.32, 0.20])
    gender = rng.choice(["Male", "Female"], size=n_rows, p=[0.56, 0.44])
    married = rng.choice(["Yes", "No"], size=n_rows, p=[0.62, 0.38])
    dependents = rng.choice([0, 1, 2, 3, 4], size=n_rows, p=[0.36, 0.22, 0.2, 0.14, 0.08])

    logit = (
        -2.1
        + 2.2 * debt_ratio
        + 0.95 * (loan_amount / np.maximum(income, 1) > 2.2)
        + 1.1 * previous_defaults
        - 0.006 * (credit_score - 650)
        + 0.35 * np.isin(employment_type, ["Unemployed", "Contract"])
        + 0.28 * np.isin(loan_purpose, ["Business", "Personal"])
        - 0.22 * (property_area == "Semiurban")
    )
    probability = 1 / (1 + np.exp(-logit))
    default_flag = rng.binomial(1, probability)
    status = np.where(default_flag == 1, "Default", rng.choice(["Approved", "Rejected"], n_rows, p=[0.82, 0.18]))

    df = pd.DataFrame(
        {
            "application_id": [f"APP{i:06d}" for i in range(1, n_rows + 1)],
            "application_date": application_date,
            "gender": gender,
            "married": married,
            "dependents": dependents,
            "age": age,
            "education": rng.choice(["Graduate", "Not Graduate"], n_rows, p=[0.72, 0.28]),
            "employment_type": employment_type,
            "annual_income": income,
            "loan_amount": loan_amount,
            "loan_term_months": rng.choice([120, 180, 240, 300, 360], n_rows, p=[0.08, 0.14, 0.26, 0.16, 0.36]),
            "credit_score": credit_score,
            "credit_history_years": credit_history_years,
            "previous_default_flag": previous_defaults,
            "property_area": property_area,
            "loan_purpose": loan_purpose,
            "interest_rate": np.clip(rng.normal(10.5, 2.1, n_rows), 5.5, 21).round(2),
            "existing_monthly_obligations": (income / 12 * debt_ratio).round(0),
            "loan_status": status,
            "default_flag": default_flag,
        }
    )

    for col, frac in {
        "gender": 0.015,
        "age": 0.01,
        "employment_type": 0.018,
        "annual_income": 0.012,
        "credit_history_years": 0.02,
        "credit_score": 0.015,
    }.items():
        mask = rng.random(n_rows) < frac
        df.loc[mask, col] = np.nan

    outlier_idx = rng.choice(df.index, size=max(10, n_rows // 100), replace=False)
    df.loc[outlier_idx, "loan_amount"] *= rng.uniform(4, 8, len(outlier_idx))
    return df


def ensure_raw_data() -> None:
    """Create the raw CSV if the user has not supplied one."""
    if RAW_DATA_FILE.exists():
        LOGGER.info("Raw data found at %s", RAW_DATA_FILE)
        return
    RAW_DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    generate_synthetic_loan_data().to_csv(RAW_DATA_FILE, index=False)
    LOGGER.info("Generated synthetic raw data at %s", RAW_DATA_FILE)

