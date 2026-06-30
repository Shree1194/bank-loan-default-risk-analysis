"""Statistical tests with business-readable outputs."""

from __future__ import annotations

import pandas as pd
from scipy.stats import chi2_contingency, f_oneway
from statsmodels.stats.outliers_influence import variance_inflation_factor
from statsmodels.tools.tools import add_constant


def run_statistical_analysis(df: pd.DataFrame) -> dict[str, pd.DataFrame]:
    """Run correlation, chi-square, ANOVA, and VIF analysis."""
    numeric_cols = [
        "annual_income",
        "loan_amount",
        "credit_score",
        "age",
        "debt_to_income_ratio",
        "loan_to_income_ratio",
        "loan_burden_percentage",
        "default_flag",
    ]
    corr = df[numeric_cols].corr(numeric_only=True).round(3)

    chi_rows = []
    for col in ["employment_type", "loan_purpose", "property_area", "credit_score_group", "income_group"]:
        table = pd.crosstab(df[col], df["default_flag"])
        stat, p_value, dof, _ = chi2_contingency(table)
        chi_rows.append(
            {
                "feature": col,
                "chi_square": round(stat, 3),
                "p_value": round(p_value, 5),
                "business_interpretation": "Statistically related to default risk"
                if p_value < 0.05
                else "No statistically significant relationship detected",
            }
        )

    anova_rows = []
    for col in ["annual_income", "loan_amount", "credit_score", "loan_burden_percentage"]:
        groups = [group[col].dropna() for _, group in df.groupby("default_flag")]
        stat, p_value = f_oneway(*groups)
        anova_rows.append(
            {
                "metric": col,
                "f_statistic": round(stat, 3),
                "p_value": round(p_value, 5),
                "business_interpretation": "Defaulted and non-defaulted customers differ materially"
                if p_value < 0.05
                else "Difference is not statistically significant",
            }
        )

    vif_features = df[
        ["annual_income", "loan_amount", "credit_score", "age", "debt_to_income_ratio", "loan_to_income_ratio"]
    ].dropna()
    vif_matrix = add_constant(vif_features)
    vif = pd.DataFrame(
        {
            "feature": vif_matrix.columns,
            "vif": [round(variance_inflation_factor(vif_matrix.values, i), 2) for i in range(vif_matrix.shape[1])],
        }
    )
    return {
        "correlation_matrix": corr,
        "chi_square_tests": pd.DataFrame(chi_rows),
        "anova_tests": pd.DataFrame(anova_rows),
        "vif": vif,
    }

