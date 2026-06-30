-- Bank Loan Default Risk Analysis: 60 interview-level SQL queries
-- Assumed table: loan_applications
-- Key columns include application_id, application_date, annual_income, loan_amount,
-- credit_score, default_flag, risk_score, scorecard_risk_band, approval_recommendation.

-- 1. Portfolio volume and default rate
SELECT COUNT(*) AS total_loans, AVG(CAST(default_flag AS FLOAT)) AS default_rate
FROM loan_applications;

-- 2. Total approved, rejected, and defaulted applications
SELECT loan_status, COUNT(*) AS applications
FROM loan_applications
GROUP BY loan_status;

-- 3. Default rate by income group
SELECT income_group, COUNT(*) AS loans, AVG(CAST(default_flag AS FLOAT)) AS default_rate
FROM loan_applications
GROUP BY income_group
ORDER BY default_rate DESC;

-- 4. Default rate by employment type
SELECT employment_type, COUNT(*) AS loans, AVG(CAST(default_flag AS FLOAT)) AS default_rate
FROM loan_applications
GROUP BY employment_type
ORDER BY default_rate DESC;

-- 5. High-risk loan purposes
SELECT loan_purpose, AVG(CAST(default_flag AS FLOAT)) AS default_rate, AVG(loan_amount) AS avg_loan
FROM loan_applications
GROUP BY loan_purpose
HAVING COUNT(*) >= 50
ORDER BY default_rate DESC;

-- 6. CASE-based credit score bands
SELECT
  CASE
    WHEN credit_score < 580 THEN 'Poor'
    WHEN credit_score < 670 THEN 'Fair'
    WHEN credit_score < 740 THEN 'Good'
    WHEN credit_score < 800 THEN 'Very Good'
    ELSE 'Excellent'
  END AS credit_band,
  COUNT(*) AS customers,
  AVG(CAST(default_flag AS FLOAT)) AS default_rate
FROM loan_applications
GROUP BY
  CASE
    WHEN credit_score < 580 THEN 'Poor'
    WHEN credit_score < 670 THEN 'Fair'
    WHEN credit_score < 740 THEN 'Good'
    WHEN credit_score < 800 THEN 'Very Good'
    ELSE 'Excellent'
  END;

-- 7. Monthly loan application trend
SELECT DATEFROMPARTS(YEAR(application_date), MONTH(application_date), 1) AS month_start, COUNT(*) AS applications
FROM loan_applications
GROUP BY DATEFROMPARTS(YEAR(application_date), MONTH(application_date), 1)
ORDER BY month_start;

-- 8. Monthly default trend
SELECT DATEFROMPARTS(YEAR(application_date), MONTH(application_date), 1) AS month_start,
       AVG(CAST(default_flag AS FLOAT)) AS default_rate
FROM loan_applications
GROUP BY DATEFROMPARTS(YEAR(application_date), MONTH(application_date), 1)
ORDER BY month_start;

-- 9. Average loan-to-income by default flag
SELECT default_flag, AVG(loan_to_income_ratio) AS avg_lti
FROM loan_applications
GROUP BY default_flag;

-- 10. Customers with heavy monthly loan burden
SELECT application_id, annual_income, loan_amount, loan_burden_percentage
FROM loan_applications
WHERE loan_burden_percentage > 0.50
ORDER BY loan_burden_percentage DESC;

-- 11. Top 10 largest loans
SELECT TOP 10 application_id, loan_amount, annual_income, default_flag
FROM loan_applications
ORDER BY loan_amount DESC;

-- 12. Portfolio exposure by property area
SELECT property_area, SUM(loan_amount) AS total_exposure, AVG(CAST(default_flag AS FLOAT)) AS default_rate
FROM loan_applications
GROUP BY property_area;

-- 13. Previous default impact
SELECT previous_default_flag, COUNT(*) AS customers, AVG(CAST(default_flag AS FLOAT)) AS default_rate
FROM loan_applications
GROUP BY previous_default_flag;

-- 14. Safe approval pool
SELECT COUNT(*) AS safest_customers
FROM loan_applications
WHERE risk_score >= 85 AND previous_default_flag = 0 AND credit_score >= 740;

-- 15. Risk band portfolio concentration
SELECT scorecard_risk_band, COUNT(*) AS customers, SUM(loan_amount) AS exposure
FROM loan_applications
GROUP BY scorecard_risk_band
ORDER BY exposure DESC;

-- 16. Revenue loss proxy from defaulted exposure
SELECT SUM(CASE WHEN default_flag = 1 THEN loan_amount ELSE 0 END) AS defaulted_exposure
FROM loan_applications;

-- 17. False approval loss proxy
SELECT SUM(loan_amount) AS false_approval_exposure
FROM loan_applications
WHERE approval_recommendation LIKE 'Approve%' AND default_flag = 1;

-- 18. Manual review population
SELECT COUNT(*) AS manual_review_count, AVG(loan_amount) AS avg_review_loan
FROM loan_applications
WHERE approval_recommendation = 'Manual Underwriting';

-- 19. Rejected customers who did not default
SELECT COUNT(*) AS potentially_missed_good_customers
FROM loan_applications
WHERE approval_recommendation = 'Reject' AND default_flag = 0;

-- 20. Window function: rank customers by exposure within risk band
SELECT application_id, scorecard_risk_band, loan_amount,
       RANK() OVER (PARTITION BY scorecard_risk_band ORDER BY loan_amount DESC) AS exposure_rank
FROM loan_applications;

-- 21. Dense rank credit score by employment type
SELECT application_id, employment_type, credit_score,
       DENSE_RANK() OVER (PARTITION BY employment_type ORDER BY credit_score DESC) AS credit_rank
FROM loan_applications;

-- 22. Row number recent applications
SELECT application_id, application_date,
       ROW_NUMBER() OVER (ORDER BY application_date DESC) AS recent_application_rank
FROM loan_applications;

-- 23. Running portfolio exposure
SELECT application_date, loan_amount,
       SUM(loan_amount) OVER (ORDER BY application_date ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_exposure
FROM loan_applications;

-- 24. Moving 3-month default rate
WITH monthly_defaults AS (
  SELECT DATEFROMPARTS(YEAR(application_date), MONTH(application_date), 1) AS month_start,
         AVG(CAST(default_flag AS FLOAT)) AS default_rate
  FROM loan_applications
  GROUP BY DATEFROMPARTS(YEAR(application_date), MONTH(application_date), 1)
)
SELECT month_start, default_rate,
       AVG(default_rate) OVER (ORDER BY month_start ROWS BETWEEN 2 PRECEDING AND CURRENT ROW) AS moving_3_month_default_rate
FROM monthly_defaults;

-- 25. LEAD monthly default rate
WITH monthly_defaults AS (
  SELECT DATEFROMPARTS(YEAR(application_date), MONTH(application_date), 1) AS month_start,
         AVG(CAST(default_flag AS FLOAT)) AS default_rate
  FROM loan_applications
  GROUP BY DATEFROMPARTS(YEAR(application_date), MONTH(application_date), 1)
)
SELECT month_start, default_rate, LEAD(default_rate) OVER (ORDER BY month_start) AS next_month_default_rate
FROM monthly_defaults;

-- 26. LAG monthly default change
WITH monthly_defaults AS (
  SELECT DATEFROMPARTS(YEAR(application_date), MONTH(application_date), 1) AS month_start,
         AVG(CAST(default_flag AS FLOAT)) AS default_rate
  FROM loan_applications
  GROUP BY DATEFROMPARTS(YEAR(application_date), MONTH(application_date), 1)
)
SELECT month_start, default_rate,
       default_rate - LAG(default_rate) OVER (ORDER BY month_start) AS month_over_month_change
FROM monthly_defaults;

-- 27. CTE for risky customers
WITH risky AS (
  SELECT * FROM loan_applications
  WHERE credit_score < 620 OR loan_burden_percentage > 0.50 OR previous_default_flag = 1
)
SELECT COUNT(*) AS risky_customers, AVG(CAST(default_flag AS FLOAT)) AS risky_default_rate
FROM risky;

-- 28. Subquery above-average loan amount
SELECT application_id, loan_amount
FROM loan_applications
WHERE loan_amount > (SELECT AVG(loan_amount) FROM loan_applications);

-- 29. Customers above peer-group average risk score
SELECT application_id, employment_type, risk_score
FROM loan_applications l
WHERE risk_score > (
  SELECT AVG(risk_score)
  FROM loan_applications p
  WHERE p.employment_type = l.employment_type
);

-- 30. Create view for executive KPIs
CREATE VIEW vw_loan_portfolio_kpis AS
SELECT COUNT(*) AS total_loans,
       AVG(CAST(default_flag AS FLOAT)) AS default_rate,
       AVG(loan_amount) AS avg_loan_amount,
       AVG(annual_income) AS avg_income,
       SUM(CASE WHEN scorecard_risk_band IN ('High Risk', 'Very High Risk') THEN 1 ELSE 0 END) AS high_risk_customers
FROM loan_applications;

-- 31. Exposure weighted default rate
SELECT SUM(loan_amount * default_flag) / NULLIF(SUM(loan_amount), 0) AS exposure_weighted_default_rate
FROM loan_applications;

-- 32. Risk score deciles
SELECT NTILE(10) OVER (ORDER BY risk_score) AS risk_score_decile, application_id, risk_score, default_flag
FROM loan_applications;

-- 33. Default rate by score decile
WITH deciles AS (
  SELECT NTILE(10) OVER (ORDER BY risk_score) AS risk_score_decile, default_flag
  FROM loan_applications
)
SELECT risk_score_decile, AVG(CAST(default_flag AS FLOAT)) AS default_rate
FROM deciles
GROUP BY risk_score_decile
ORDER BY risk_score_decile;

-- 34. Loan term risk
SELECT loan_term_months, COUNT(*) AS loans, AVG(CAST(default_flag AS FLOAT)) AS default_rate
FROM loan_applications
GROUP BY loan_term_months;

-- 35. Age group risk
SELECT age_group, COUNT(*) AS customers, AVG(CAST(default_flag AS FLOAT)) AS default_rate
FROM loan_applications
GROUP BY age_group;

-- 36. Gender risk comparison
SELECT gender, AVG(CAST(default_flag AS FLOAT)) AS default_rate, AVG(credit_score) AS avg_credit_score
FROM loan_applications
GROUP BY gender;

-- 37. Marital status risk comparison
SELECT married, AVG(CAST(default_flag AS FLOAT)) AS default_rate, AVG(loan_amount) AS avg_loan
FROM loan_applications
GROUP BY married;

-- 38. Education risk comparison
SELECT education, AVG(CAST(default_flag AS FLOAT)) AS default_rate, AVG(annual_income) AS avg_income
FROM loan_applications
GROUP BY education;

-- 39. Segment profitability proxy
SELECT customer_segment, COUNT(*) AS customers,
       SUM(loan_amount * interest_rate / 100) AS gross_interest_proxy,
       SUM(CASE WHEN default_flag = 1 THEN loan_amount ELSE 0 END) AS loss_proxy
FROM loan_applications
GROUP BY customer_segment
HAVING COUNT(*) >= 25
ORDER BY gross_interest_proxy - loss_proxy DESC;

-- 40. Best low-risk segments
SELECT TOP 10 customer_segment, COUNT(*) AS customers, AVG(CAST(default_flag AS FLOAT)) AS default_rate
FROM loan_applications
GROUP BY customer_segment
HAVING COUNT(*) >= 25
ORDER BY default_rate ASC, customers DESC;

-- 41. Worst high-risk segments
SELECT TOP 10 customer_segment, COUNT(*) AS customers, AVG(CAST(default_flag AS FLOAT)) AS default_rate
FROM loan_applications
GROUP BY customer_segment
HAVING COUNT(*) >= 25
ORDER BY default_rate DESC, customers DESC;

-- 42. Inner join example: join applications to branch table
SELECT l.application_id, b.branch_name, l.loan_amount, l.default_flag
FROM loan_applications l
INNER JOIN branches b ON l.branch_id = b.branch_id;

-- 43. Left join example: keep all applications even without collections record
SELECT l.application_id, l.default_flag, c.days_past_due, c.collection_status
FROM loan_applications l
LEFT JOIN collections c ON l.application_id = c.application_id;

-- 44. Find applications missing collection data
SELECT l.application_id
FROM loan_applications l
LEFT JOIN collections c ON l.application_id = c.application_id
WHERE c.application_id IS NULL;

-- 45. High risk with no previous default
SELECT application_id, risk_score, credit_score, loan_burden_percentage
FROM loan_applications
WHERE scorecard_risk_band IN ('High Risk', 'Very High Risk') AND previous_default_flag = 0;

-- 46. Approval policy simulation
SELECT
  CASE WHEN risk_score >= 70 THEN 'Approve Policy' ELSE 'Reject/Review Policy' END AS policy_decision,
  COUNT(*) AS customers,
  AVG(CAST(default_flag AS FLOAT)) AS default_rate,
  SUM(loan_amount) AS exposure
FROM loan_applications
GROUP BY CASE WHEN risk_score >= 70 THEN 'Approve Policy' ELSE 'Reject/Review Policy' END;

-- 47. Customers by income and credit score grid
SELECT income_group, credit_score_group, COUNT(*) AS customers, AVG(CAST(default_flag AS FLOAT)) AS default_rate
FROM loan_applications
GROUP BY income_group, credit_score_group
ORDER BY income_group, credit_score_group;

-- 48. Average EMI by loan purpose
SELECT loan_purpose, AVG(monthly_emi_estimate) AS avg_emi
FROM loan_applications
GROUP BY loan_purpose;

-- 49. Max exposure by property area
SELECT property_area, MAX(loan_amount) AS max_loan_amount
FROM loan_applications
GROUP BY property_area;

-- 50. Customers with both high credit score and high burden
SELECT application_id, credit_score, loan_burden_percentage, default_flag
FROM loan_applications
WHERE credit_score >= 740 AND loan_burden_percentage >= 0.45;

-- 51. Portfolio share by risk band
SELECT scorecard_risk_band,
       COUNT(*) * 1.0 / SUM(COUNT(*)) OVER () AS customer_share,
       SUM(loan_amount) * 1.0 / SUM(SUM(loan_amount)) OVER () AS exposure_share
FROM loan_applications
GROUP BY scorecard_risk_band;

-- 52. Default count and non-default count by risk band
SELECT scorecard_risk_band,
       SUM(CASE WHEN default_flag = 1 THEN 1 ELSE 0 END) AS defaults,
       SUM(CASE WHEN default_flag = 0 THEN 1 ELSE 0 END) AS non_defaults
FROM loan_applications
GROUP BY scorecard_risk_band;

-- 53. Median-like percentile credit score, SQL Server 2012+
SELECT DISTINCT scorecard_risk_band,
       PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY credit_score) OVER (PARTITION BY scorecard_risk_band) AS median_credit_score
FROM loan_applications;

-- 54. Rank loan purposes by default rate
WITH purpose_risk AS (
  SELECT loan_purpose, AVG(CAST(default_flag AS FLOAT)) AS default_rate
  FROM loan_applications
  GROUP BY loan_purpose
)
SELECT loan_purpose, default_rate, RANK() OVER (ORDER BY default_rate DESC) AS risk_rank
FROM purpose_risk;

-- 55. Duplicate application check
SELECT application_id, COUNT(*) AS duplicate_count
FROM loan_applications
GROUP BY application_id
HAVING COUNT(*) > 1;

-- 56. Null quality audit
SELECT
  SUM(CASE WHEN annual_income IS NULL THEN 1 ELSE 0 END) AS missing_income,
  SUM(CASE WHEN credit_score IS NULL THEN 1 ELSE 0 END) AS missing_credit_score,
  SUM(CASE WHEN employment_type IS NULL THEN 1 ELSE 0 END) AS missing_employment_type
FROM loan_applications;

-- 57. Outlier loans above 99th percentile
WITH percentile AS (
  SELECT DISTINCT PERCENTILE_CONT(0.99) WITHIN GROUP (ORDER BY loan_amount) OVER () AS p99_loan
  FROM loan_applications
)
SELECT l.application_id, l.loan_amount
FROM loan_applications l
CROSS JOIN percentile p
WHERE l.loan_amount > p.p99_loan;

-- 58. High income customers with poor credit
SELECT application_id, annual_income, credit_score, default_flag
FROM loan_applications
WHERE annual_income >= 120000 AND credit_score < 580;

-- 59. Scorecard override candidates
SELECT application_id, risk_score, approval_recommendation, credit_score, loan_burden_percentage
FROM loan_applications
WHERE approval_recommendation = 'Reject' AND credit_score >= 760 AND loan_burden_percentage < 0.25;

-- 60. Final executive summary query
SELECT
  COUNT(*) AS total_applications,
  SUM(loan_amount) AS total_exposure,
  AVG(CAST(default_flag AS FLOAT)) AS default_rate,
  AVG(risk_score) AS avg_risk_score,
  SUM(CASE WHEN approval_recommendation = 'Reject' THEN 1 ELSE 0 END) AS recommended_rejections,
  SUM(CASE WHEN default_flag = 1 THEN loan_amount ELSE 0 END) AS defaulted_exposure
FROM loan_applications;
