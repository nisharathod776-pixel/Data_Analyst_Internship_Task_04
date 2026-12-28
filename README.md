# Retail Profitability Improvement – Task 04

## 1. Project Overview

This project is part of my Data Analyst Internship. The objective is to analyse retail sales performance, identify profitability improvement opportunities, and provide data-driven business recommendations.

## 2. Business Objectives

- Analyse overall retail business performance.
- Identify categories and regions requiring improvement.
- Evaluate gross profit, gross margin and return rates.
- Estimate the illustrative financial impact of three recommendations.
- Validate the analysis and document the results.

## 3. Dataset and Data Cleaning

Original dataset: `retail-sales-raw (2).csv`

- Original records: 525
- Accepted cleaned records: 483
- Duplicate records removed: 25
- Problematic records quarantined: 17

Cleaned dataset: `data/processed/retail-sales-cleaned.csv`

## 4. Tools and Technologies

- Python
- Pandas
- Microsoft Excel
- CSV files
- PowerShell
- Git and GitHub

## 5. Overall Business Performance

| Metric | Result |
|---|---:|
| Total Transactions | 483 |
| Returned Transactions | 39 |
| Non-Returned Transactions | 444 |
| Net Sales | Rs. 699,180.00 |
| Total Cost | Rs. 454,517.12 |
| Gross Profit | Rs. 244,662.88 |
| Gross Margin | 34.99% |
| Return Rate | 8.07% |

## 6. Key Findings

### Office Category
- Gross margin: 33.91%, the lowest among the four categories.
- Opportunity: Review supplier costs, pricing and discount practices.

### Electronics Category
- Return rate: 10.08%, the highest among the four categories.
- Opportunity: Investigate product quality, descriptions and customer return reasons.

### South Region
- Gross margin: 33.57%, the lowest among the four regions.
- Return rate: 9.73%, the highest among the four regions.
- Opportunity: Review product mix, pricing and regional return patterns.

## 7. Recommendations and Illustrative Impact

| Rank | Recommendation | Assumption | Estimated Impact |
|---|---|---|---:|
| 1 | Improve Office margin | Increase by 1 percentage point | Rs. 1,724.20 |
| 2 | Reduce Electronics returns | Reduce return rate by 2 percentage points | Rs. 1,426.56 |
| 3 | Improve South margin | Increase by 1 percentage point | Rs. 1,424.00 |

These are illustrative scenarios, not guaranteed outcomes. They use different assumptions and may overlap, so the estimates should not be added together.

## 8. Validation

Three validation cases were executed:

| Test | Observed Result | Status |
|---|---|---|
| Overall KPI validation | Expected KPI values matched | PASS |
| Category profitability validation | Expected category values matched | PASS |
| Impact calculation validation | Expected impact values matched | PASS |

Evidence:
- `validation/validation_results.csv`
- `evidence/validation_console_output.txt`

## 9. Project Workflow

1. Collected the original retail sales dataset.
2. Inspected the dataset and data dictionary.
3. Cleaned duplicate and problematic records.
4. Prepared the cleaned dataset.
5. Analysed overall business performance.
6. Calculated category, regional and monthly profitability.
7. Identified three business improvement opportunities.
8. Calculated illustrative financial impact.
9. Executed validation checks.
10. Prepared the decision memo and presentation.

## 10. Project Deliverables

- Cleaned dataset: `data/processed/retail-sales-cleaned.csv`
- Analysis files: `analysis/`
- Decision memo: `decision_memo/decision_memo.md`
- Presentation: `presentation/`
- Validation results: `validation/validation_results.csv`
- Console evidence: `evidence/validation_console_output.txt`

## 11. Limitations

- The dataset is simulated practice data.
- Supplier-level cost information is unavailable.
- Actual product return reasons are unavailable.
- Financial impact estimates depend on assumptions.
- Recommendations should be investigated and tested before implementation.
- Estimated impacts are not guaranteed outcomes.

## 12. Conclusion

The analysis identified three opportunities to improve retail profitability: improving Office category margins, investigating Electronics returns, and improving South region profitability.

This project demonstrates the use of data cleaning, analysis, validation and business reasoning to support data-driven decisions.