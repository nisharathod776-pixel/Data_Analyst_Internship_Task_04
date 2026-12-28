
# Task 04 - Illustrative Business Impact Calculations

# Observed values from Task 02 profitability reports

office_sales = 172420.00
south_sales = 142400.00

electronics_transactions = 129
electronics_returns = 13
electronics_gross_profit = 64139.99

# Scenario 1: Improve Office gross margin by 1 percentage point
office_margin_improvement = 0.01
office_impact = office_sales * office_margin_improvement

# Scenario 2: Improve South gross margin by 1 percentage point
south_margin_improvement = 0.01
south_impact = south_sales * south_margin_improvement

# Scenario 3: Reduce Electronics return rate by 2 percentage points
return_rate_reduction = 0.02

non_returned_electronics = (
    electronics_transactions - electronics_returns
)

average_profit_per_transaction = (
    electronics_gross_profit / non_returned_electronics
)

estimated_avoided_returns = (
    electronics_transactions * return_rate_reduction
)

electronics_impact = (
    estimated_avoided_returns * average_profit_per_transaction
)

# Display results
print("TASK 04 - ILLUSTRATIVE IMPACT ESTIMATES")
print("---------------------------------------")

print(f"Office improvement: Rs. {office_impact:.2f}")
print(f"South improvement: Rs. {south_impact:.2f}")
print(f"Electronics improvement: Rs. {electronics_impact:.2f}")

print("---------------------------------------")
print("These are scenario estimates, not guaranteed results.")
