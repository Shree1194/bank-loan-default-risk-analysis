"""Professional data cleaning routines for loan risk analysis."""

from __future__ import annotations

import logging

import numpy as np
import pandas as pd

LOGGER = logging.getLogger(__name__)


def _title_case(series: pd.Series) -> pd.Series:
    return series.astype("string").str.strip().str.replace("_", " ", regex=False).str.title()


def clean_loan_data(df: pd.DataFrame) -> pd.DataFrame:
    """Clean raw loan applications and standardize analytical fields."""
    data = df.copy()
    data.columns = [c.strip().lower().replace(" ", "_") for c in data.columns]
    data = data.drop_duplicates(subset=["application_id"] if "application_id" in data else None)

    numeric_cols = [
        "age",
        "annual_income",
        "loan_amount",
        "loan_term_months",
        "credit_score",
        "credit_history_years",
        "existing_monthly_obligations",
        "interest_rate",
        "dependents",
    ]
    for col in numeric_cols:
        if col in data:
            data[col] = pd.to_numeric(data[col], errors="coerce")

    if "application_date" in data:
        data["application_date"] = pd.to_datetime(data["application_date"], errors="coerce")
        data = data[data["application_date"].between("2000-01-01", pd.Timestamp.today())]

    for col in ["gender", "married", "education", "employment_type", "property_area", "loan_purpose", "loan_status"]:
        if col in data:
            data[col] = _title_case(data[col])
            data[col] = data[col].fillna("Unknown")

    data.loc[data["loan_amount"] <= 0, "loan_amount"] = np.nan
    data.loc[data["annual_income"] <= 0, "annual_income"] = np.nan
    data.loc[~data["age"].between(18, 100), "age"] = np.nan
    data.loc[~data["credit_score"].between(300, 850), "credit_score"] = np.nan

    for col in ["annual_income", "loan_amount", "age", "credit_score", "credit_history_years", "existing_monthly_obligations"]:
        data[col] = data[col].fillna(data[col].median())

    for col in ["employment_type", "gender"]:
        data[col] = data[col].replace("Unknown", data[col].mode(dropna=True)[0])

    for col in ["annual_income", "loan_amount", "existing_monthly_obligations"]:
        lower, upper = data[col].quantile([0.01, 0.99])
        data[col] = data[col].clip(lower, upper)

    data["previous_default_flag"] = data["previous_default_flag"].fillna(0).astype(int)
    data["default_flag"] = data["default_flag"].fillna(0).astype(int)
    data["dependents"] = data["dependents"].fillna(0).astype(int)
    LOGGER.info("Cleaned dataset shape: %s", data.shape)
    return data

