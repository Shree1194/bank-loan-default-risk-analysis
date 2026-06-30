"""Feature engineering for banking risk analytics."""

from __future__ import annotations

import numpy as np
import pandas as pd


def add_features(df: pd.DataFrame) -> pd.DataFrame:
    """Create business-friendly features used by analytics, ML, and scorecards."""
    data = df.copy()
    monthly_income = data["annual_income"] / 12
    monthly_rate = data["interest_rate"] / 100 / 12
    term = data["loan_term_months"].clip(lower=1)
    data["monthly_emi_estimate"] = (
        data["loan_amount"] * monthly_rate * (1 + monthly_rate) ** term / ((1 + monthly_rate) ** term - 1)
    ).replace([np.inf, -np.inf], np.nan).fillna(data["loan_amount"] / term)
    data["debt_to_income_ratio"] = data["existing_monthly_obligations"] / monthly_income
    data["loan_to_income_ratio"] = data["loan_amount"] / data["annual_income"]
    data["total_monthly_obligations"] = data["existing_monthly_obligations"] + data["monthly_emi_estimate"]
    data["loan_burden_percentage"] = data["total_monthly_obligations"] / monthly_income

    data["income_group"] = pd.cut(
        data["annual_income"],
        bins=[0, 40000, 75000, 120000, np.inf],
        labels=["Low Income", "Middle Income", "Upper Middle Income", "High Income"],
    )
    data["age_group"] = pd.cut(
        data["age"], bins=[17, 25, 35, 50, 65, np.inf], labels=["18-25", "26-35", "36-50", "51-65", "65+"]
    )
    data["credit_score_group"] = pd.cut(
        data["credit_score"],
        bins=[299, 579, 669, 739, 799, 850],
        labels=["Poor", "Fair", "Good", "Very Good", "Excellent"],
    )
    data["employment_length_group"] = pd.cut(
        data["credit_history_years"],
        bins=[-1, 1, 5, 10, 20, np.inf],
        labels=["New", "Short", "Established", "Long", "Very Long"],
    )
    data["family_size_group"] = pd.cut(
        data["dependents"] + data["married"].eq("Yes").astype(int) + 1,
        bins=[0, 1, 3, np.inf],
        labels=["Single", "Small Family", "Large Family"],
    )
    data["loan_purpose_category"] = data["loan_purpose"].replace(
        {"Debt Consolidation": "Personal", "Business": "Commercial"}
    )
    data["customer_segment"] = (
        data["income_group"].astype(str)
        + " | "
        + data["credit_score_group"].astype(str)
        + " | "
        + data["employment_type"].astype(str)
    )
    risk_points = (
        (data["credit_score"] < 620).astype(int) * 25
        + (data["loan_burden_percentage"] > 0.45).astype(int) * 25
        + (data["previous_default_flag"] == 1).astype(int) * 30
        + data["employment_type"].isin(["Unemployed", "Contract"]).astype(int) * 10
        + (data["loan_to_income_ratio"] > 2.5).astype(int) * 10
    )
    data["risk_category"] = pd.cut(
        risk_points,
        bins=[-1, 15, 35, 60, 100],
        labels=["Low Risk", "Medium Risk", "High Risk", "Very High Risk"],
    )
    return data

