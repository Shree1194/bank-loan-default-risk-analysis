"""Exploratory visualization generation."""

from __future__ import annotations

import logging

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from src.config import IMAGE_DIR

LOGGER = logging.getLogger(__name__)
sns.set_theme(style="whitegrid", palette="Set2")


def _save_fig(name: str) -> None:
    IMAGE_DIR.mkdir(parents=True, exist_ok=True)
    plt.tight_layout()
    plt.savefig(IMAGE_DIR / f"{name}.png", dpi=160, bbox_inches="tight")
    plt.close()


def generate_visualizations(df: pd.DataFrame) -> None:
    """Create 35+ portfolio-grade EDA charts."""
    specs = [
        ("default_rate", lambda: sns.countplot(data=df, x="default_flag")),
        ("loan_amount_distribution", lambda: sns.histplot(data=df, x="loan_amount", kde=True)),
        ("income_distribution", lambda: sns.histplot(data=df, x="annual_income", kde=True)),
        ("age_distribution", lambda: sns.histplot(data=df, x="age", kde=True)),
        ("credit_score_distribution", lambda: sns.histplot(data=df, x="credit_score", kde=True)),
        ("employment_type_default", lambda: sns.barplot(data=df, x="employment_type", y="default_flag")),
        ("loan_purpose_default", lambda: sns.barplot(data=df, x="loan_purpose", y="default_flag")),
        ("credit_history_default", lambda: sns.boxplot(data=df, x="default_flag", y="credit_history_years")),
        ("income_group_default", lambda: sns.barplot(data=df, x="income_group", y="default_flag")),
        ("gender_default", lambda: sns.barplot(data=df, x="gender", y="default_flag")),
        ("married_default", lambda: sns.barplot(data=df, x="married", y="default_flag")),
        ("property_area_default", lambda: sns.barplot(data=df, x="property_area", y="default_flag")),
        ("loan_burden_default", lambda: sns.boxplot(data=df, x="default_flag", y="loan_burden_percentage")),
        ("debt_to_income_default", lambda: sns.boxplot(data=df, x="default_flag", y="debt_to_income_ratio")),
        ("loan_to_income_default", lambda: sns.boxplot(data=df, x="default_flag", y="loan_to_income_ratio")),
        ("risk_category_volume", lambda: sns.countplot(data=df, x="risk_category")),
        ("risk_category_default", lambda: sns.barplot(data=df, x="risk_category", y="default_flag")),
        ("score_band_default", lambda: sns.barplot(data=df, x="scorecard_risk_band", y="default_flag")),
        ("age_group_default", lambda: sns.barplot(data=df, x="age_group", y="default_flag")),
        ("family_size_default", lambda: sns.barplot(data=df, x="family_size_group", y="default_flag")),
        ("monthly_emi_distribution", lambda: sns.histplot(data=df, x="monthly_emi_estimate", kde=True)),
        ("obligations_distribution", lambda: sns.histplot(data=df, x="total_monthly_obligations", kde=True)),
        ("income_vs_loan_scatter", lambda: sns.scatterplot(data=df, x="annual_income", y="loan_amount", hue="default_flag")),
        ("credit_score_vs_burden", lambda: sns.scatterplot(data=df, x="credit_score", y="loan_burden_percentage", hue="default_flag")),
        ("loan_amount_box_by_purpose", lambda: sns.boxplot(data=df, x="loan_purpose", y="loan_amount")),
        ("income_box_by_employment", lambda: sns.boxplot(data=df, x="employment_type", y="annual_income")),
        ("default_by_previous_default", lambda: sns.barplot(data=df, x="previous_default_flag", y="default_flag")),
        ("approval_recommendation_count", lambda: sns.countplot(data=df, x="approval_recommendation")),
        ("approval_recommendation_default", lambda: sns.barplot(data=df, x="approval_recommendation", y="default_flag")),
        ("loan_term_default", lambda: sns.barplot(data=df, x="loan_term_months", y="default_flag")),
        ("interest_rate_default_box", lambda: sns.boxplot(data=df, x="default_flag", y="interest_rate")),
        ("education_default", lambda: sns.barplot(data=df, x="education", y="default_flag")),
        ("dependents_default", lambda: sns.barplot(data=df, x="dependents", y="default_flag")),
        ("risk_score_distribution", lambda: sns.histplot(data=df, x="risk_score", kde=True)),
        ("monthly_default_trend", lambda: df.set_index("application_date").resample("ME")["default_flag"].mean().plot()),
        ("loan_approval_trend", lambda: df.set_index("application_date").resample("ME")["application_id"].count().plot()),
    ]

    for name, plotter in specs:
        plt.figure(figsize=(10, 6))
        plotter()
        plt.xticks(rotation=30, ha="right")
        _save_fig(name)

    plt.figure(figsize=(11, 8))
    sns.heatmap(df.select_dtypes("number").corr(), cmap="RdYlGn", center=0)
    _save_fig("correlation_heatmap")

    plt.figure(figsize=(8, 5))
    missing = df.isna().mean().sort_values(ascending=False).head(20)
    sns.barplot(x=missing.values, y=missing.index)
    _save_fig("missing_value_profile")
    LOGGER.info("Generated %s EDA charts in %s", len(specs) + 2, IMAGE_DIR)

