"""Banking-style risk scorecard."""

from __future__ import annotations

import numpy as np
import pandas as pd


def build_scorecard(df: pd.DataFrame) -> pd.DataFrame:
    """Generate 1-100 risk scores and approval recommendations."""
    data = df.copy()
    score = np.full(len(data), 100.0)
    score -= np.clip((720 - data["credit_score"]) / 420, 0, 1) * 30
    score -= np.clip(data["loan_burden_percentage"] / 0.75, 0, 1) * 25
    score -= np.clip(data["loan_to_income_ratio"] / 4, 0, 1) * 15
    score -= data["previous_default_flag"] * 18
    score -= data["employment_type"].isin(["Unemployed", "Contract"]).astype(int) * 8
    score -= np.clip((50000 - data["annual_income"]) / 50000, 0, 1) * 4
    data["risk_score"] = np.clip(score, 1, 100).round(0).astype(int)
    data["scorecard_risk_band"] = pd.cut(
        data["risk_score"],
        bins=[0, 30, 50, 70, 85, 100],
        labels=["Very High Risk", "High Risk", "Medium Risk", "Low Risk", "Very Low Risk"],
    )
    data["approval_recommendation"] = np.select(
        [
            data["risk_score"] >= 85,
            data["risk_score"].between(70, 84),
            data["risk_score"].between(50, 69),
            data["risk_score"] < 50,
        ],
        ["Approve", "Approve With Review", "Manual Underwriting", "Reject"],
        default="Manual Underwriting",
    )
    return data

