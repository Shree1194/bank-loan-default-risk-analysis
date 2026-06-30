# Bank Loan Default Risk Analysis

Enterprise-style credit risk analytics project for Data Analyst, Credit Risk Analyst, Banking Analytics, Risk Analyst, and Financial Analyst interviews.

## Business Problem
Banks need to approve profitable borrowers while reducing default exposure. This project analyzes loan applications, identifies high-risk segments, builds predictive models, and creates a scorecard-driven approval strategy.

## Dataset
The pipeline uses `data/raw/loan_applications.csv`. If that file is not present, it generates a realistic synthetic lending dataset so the project runs end-to-end without Kaggle credentials. You can replace the generated file with Home Credit Default Risk or Loan Prediction data after mapping column names.

## Architecture
```text
data/raw -> cleaning -> feature engineering -> scorecard -> EDA/statistics/ML -> reports/dashboard assets
```

## Project Structure
```text
data/raw/                 Raw loan applications
data/cleaned/             Cleaned, featured, and scored exports
notebooks/                Notebook entry point
sql/                      60 SQL interview queries
src/                      Modular Python pipeline
models/                   Trained model artifacts
dashboard/                Power BI dashboard specification
reports/                  Excel outputs and interview assets
images/                   Generated EDA charts
```

## Workflow
1. Data cleaning: missing values, duplicates, invalid amounts, date validation, category normalization, outlier clipping.
2. Feature engineering: debt-to-income, loan-to-income, EMI, family size, credit score bands, income groups, risk categories, customer segments.
3. EDA: 35+ charts covering default rates, distributions, segments, risk bands, trends, scatterplots, boxplots, and heatmaps.
4. Statistical analysis: correlation, chi-square, ANOVA, hypothesis testing outputs, feature ranking, and VIF.
5. Machine learning: logistic regression, decision tree, random forest, and optional XGBoost.
6. Risk scorecard: 1-100 score with Very Low Risk through Very High Risk bands and approval recommendations.
7. SQL analytics: 60 interview-level queries using joins, CTEs, window functions, CASE, views, subqueries, and aggregations.
8. Dashboard design: six-page executive Power BI dashboard blueprint.

## Installation
```bash
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
python -m src.pipeline
```

## Key KPIs
- Total loans
- Default rate
- Total exposure
- Average loan amount
- Average income
- Average credit score
- High-risk customers
- Estimated revenue loss
- False approval exposure
- Portfolio risk percentage

## Business Recommendations
- Tighten approvals for applicants with high loan burden, weak credit history, and previous defaults.
- Route medium-risk applicants to manual underwriting instead of automatic rejection to preserve growth.
- Use risk-score cutoffs to simulate conservative, balanced, and growth lending policies.
- Monitor exposure-weighted default rate, not just customer-count default rate.
- Build executive reporting around risk bands, customer segments, and loan purpose concentration.

## Machine Learning Strategy
For credit risk, recall and ROC-AUC matter because missed defaulters create direct loss exposure. The recommended model should balance predictive strength with explainability. Logistic regression is useful for transparent policy discussion, while random forest or XGBoost can improve ranking power.

## Dashboard Overview
The Power BI design includes Executive Summary, Customer Profile, Default Risk, Loan Portfolio, Risk Scorecard, and Business Recommendations pages. Use `data/cleaned/loan_applications_features.csv` as the main fact table.

## Future Improvements
- Add real Kaggle source mapping scripts.
- Add SHAP model explainability.
- Add unit tests and CI checks.
- Add model monitoring for data drift and score drift.
- Add fair lending and bias diagnostics.
