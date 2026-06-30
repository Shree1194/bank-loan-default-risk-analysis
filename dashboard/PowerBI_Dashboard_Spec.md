# Power BI Dashboard Specification

## Theme
Use a dark executive banking theme with charcoal background, white labels, muted gridlines, green for low risk, amber for medium risk, and red for high risk.

## Page 1: Executive Summary
- KPI cards: Total Loans, Default Rate, Total Exposure, Average Loan Amount, Average Income, Average Credit Score, Portfolio Risk %
- Trend: monthly applications and monthly default rate
- Bar chart: risk band concentration
- Executive slicers: date, property area, employment type, loan purpose

## Page 2: Customer Profile
- Customer count by age group, income group, gender, marital status, education, dependents
- Scatter: annual income vs loan amount colored by default flag
- Matrix: income group by credit score group with default rate conditional formatting

## Page 3: Default Risk
- Heatmap: credit score group by loan burden band
- Boxplots: loan amount, income, credit score by default flag
- Top high-risk segments table
- Drill-through to individual applicant profile

## Page 4: Loan Portfolio
- Exposure by loan purpose, property area, loan term, and employment type
- KPI: exposure-weighted default rate
- Dynamic title responding to slicer selection

## Page 5: Risk Scorecard
- Gauge: average risk score
- Distribution: risk score histogram
- Table: application_id, risk_score, risk band, approval recommendation
- Tooltip: credit score, previous default flag, loan burden percentage

## Page 6: Business Recommendations
- Approval policy simulation
- Estimated defaulted exposure and false approval exposure
- Recommended actions by risk band
- Bookmark buttons for Conservative, Balanced, and Growth policies

## Suggested DAX Measures
```DAX
Total Loans = COUNTROWS('loan_applications')
Default Rate = AVERAGE('loan_applications'[default_flag])
Total Exposure = SUM('loan_applications'[loan_amount])
Average Loan Amount = AVERAGE('loan_applications'[loan_amount])
High Risk Customers = CALCULATE(COUNTROWS('loan_applications'), 'loan_applications'[scorecard_risk_band] IN {"High Risk", "Very High Risk"})
Estimated Revenue Loss = CALCULATE(SUM('loan_applications'[loan_amount]), 'loan_applications'[default_flag] = 1)
Portfolio Risk % = DIVIDE([High Risk Customers], [Total Loans])
False Approval Exposure = CALCULATE(SUM('loan_applications'[loan_amount]), 'loan_applications'[default_flag] = 1, LEFT('loan_applications'[approval_recommendation], 7) = "Approve")
```
