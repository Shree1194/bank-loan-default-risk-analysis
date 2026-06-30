# Interview Preparation

## 60 SQL Interview Questions
1. How do you calculate default rate by customer segment?
2. When would you use `HAVING` instead of `WHERE`?
3. Explain `INNER JOIN` vs `LEFT JOIN` using applications and collections tables.
4. How do you identify duplicate loan applications?
5. How would you calculate month-over-month default rate?
6. What is a CTE and why is it useful?
7. Explain `ROW_NUMBER`, `RANK`, and `DENSE_RANK`.
8. How do window functions help credit risk analysis?
9. How would you calculate exposure-weighted default rate?
10. How do you create a SQL view for executive KPIs?
11. How would you find high-risk customers within each branch?
12. How do you audit null values in SQL?
13. How would you write a CASE statement for credit score bands?
14. What is a correlated subquery?
15. How would you find customers above their peer average loan amount?
16. How do you calculate running portfolio exposure?
17. What is `PARTITION BY`?
18. How do `LEAD` and `LAG` support trend analysis?
19. How would you detect outlier loan amounts?
20. How do you calculate portfolio share by risk band?
21. How would you optimize a slow GROUP BY query?
22. What indexes would help a loan risk dashboard?
23. How do you handle divide-by-zero in SQL?
24. What is the difference between `UNION` and `UNION ALL`?
25. How do you validate row counts after a join?
26. How do you calculate approval rate?
27. How do you calculate bad rate?
28. How would you design a star schema for this project?
29. What is a fact table?
30. What dimensions would you use for a lending dashboard?
31. How do you compare risk across loan purposes?
32. How would you calculate false approval exposure?
33. How do you bucket continuous variables?
34. How do you write a rolling average?
35. What does `NULLIF` do?
36. How would you rank branches by loss exposure?
37. What is a materialized view?
38. How would you reconcile source and cleaned tables?
39. How do you calculate customer lifetime exposure?
40. How would you profile categorical columns?
41. What is a primary key?
42. What is referential integrity?
43. How do you prevent double-counting in joins?
44. How would you write a query for top 10 risky segments?
45. How do you compare default rate before and after a policy change?
46. What is a self join?
47. How would you handle slowly changing dimensions?
48. How do you calculate median in SQL?
49. What is a temporary table?
50. When would you use a subquery instead of a join?
51. How do you validate dashboard numbers from SQL?
52. What is query execution order?
53. How do you calculate vintage default rates?
54. How would you segment customers by income and credit score?
55. How do you create an approval policy simulation in SQL?
56. What makes a SQL query interview-ready?
57. How do you explain SQL output to non-technical stakeholders?
58. How would you find rejected customers who looked safe?
59. How do you calculate portfolio concentration risk?
60. How would you monitor daily data quality?

## 50 Python Questions
1. Why use Pandas for credit risk analysis?
2. How do you handle missing values?
3. Median imputation vs mean imputation?
4. How do you detect outliers?
5. How do you clip outliers?
6. How do you convert dates safely?
7. How do you create bins with `pd.cut`?
8. How do you calculate default rate in Pandas?
9. How do you group by multiple columns?
10. How do you build reusable cleaning functions?
11. Why use type hints?
12. Why use logging?
13. How do you save model artifacts?
14. How do you avoid data leakage?
15. What is a Scikit-learn Pipeline?
16. What does ColumnTransformer do?
17. Why one-hot encode categorical fields?
18. Why scale features for logistic regression?
19. How do you split train and test data?
20. Why stratify the split?
21. How do you calculate ROC-AUC?
22. How do you make a confusion matrix?
23. How do you compare models?
24. How do you export Excel reports?
25. How do you generate charts programmatically?
26. Matplotlib vs Seaborn vs Plotly?
27. How do you make code PEP8 compliant?
28. How do you structure a data project?
29. How do you handle exceptions?
30. How would you add unit tests?
31. How do you use virtual environments?
32. What are docstrings?
33. How do you optimize Pandas performance?
34. How do you identify duplicate records?
35. How do you merge dataframes?
36. How do you validate schema?
37. How do you profile data quality?
38. How do you calculate feature importance?
39. How do you build a risk score?
40. How do you automate a pipeline?
41. What is class imbalance?
42. How do you handle imbalanced data?
43. What is cross-validation?
44. What is overfitting?
45. What is regularization?
46. What is random state?
47. How do you make results reproducible?
48. How do you package a project?
49. How do you read large CSV files?
50. How do you explain Python results to business users?

## Statistics, ML, Power BI, Banking, HR
- Statistics: correlation, chi-square, ANOVA, hypothesis testing, p-values, confidence intervals, multicollinearity, VIF, sampling bias, statistical significance.
- Machine Learning: logistic regression, decision trees, random forests, XGBoost, precision, recall, F1, ROC-AUC, threshold tuning, business cost functions, model monitoring.
- Power BI: relationships, star schema, DAX measures, slicers, bookmarks, drill-through, tooltips, dynamic titles, row-level security, refresh strategy.
- Banking analytics: default risk, exposure, loss given default, probability of default, approval policy, scorecards, adverse selection, portfolio concentration, fair lending, model governance.
- HR: ownership, stakeholder communication, conflict resolution, ambiguity, deadlines, quality, executive storytelling, learning mindset.

## STAR Project Explanation
Situation: A bank needed a clearer view of loan default risk and approval quality.

Task: I built an end-to-end analytics solution covering data cleaning, feature engineering, EDA, statistical validation, predictive modeling, SQL analytics, scorecards, and dashboard design.

Action: I cleaned missing and invalid records, engineered lending features such as loan burden and loan-to-income ratio, tested relationships with chi-square and ANOVA, trained classification models, and built a 1-100 risk scorecard with approval recommendations.

Result: The project identifies high-risk customer segments, quantifies defaulted exposure, supports policy simulation, and gives executives a dashboard-ready view of portfolio risk.
