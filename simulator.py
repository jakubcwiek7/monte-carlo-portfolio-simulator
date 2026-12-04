import numpy as np

np.random.seed(33)

INITIAL_CAPITAL = 100_000
MONTHLY_CONTRIBUTION = 1_000
INVESTMENT_HORIZON_YEARS = 20
EXPECTED_ANNUAL_RETURN = 0.09
ANNUAL_VOLATILITY = 0.15

total_months = INVESTMENT_HORIZON_YEARS * 12
monthly_expected_return = (1 + EXPECTED_ANNUAL_RETURN) ** (1 / 12) - 1
monthly_volatility = ANNUAL_VOLATILITY / np.sqrt(12)

monthly_returns = np.random.normal(
    loc=monthly_expected_return,
    scale=monthly_volatility,
    size=total_months,
)

current_portfolio_value = INITIAL_CAPITAL
portfolio_history = [current_portfolio_value]

for monthly_return in monthly_returns:
    current_portfolio_value *= (1 + monthly_return)
    current_portfolio_value += MONTHLY_CONTRIBUTION
    portfolio_history.append(current_portfolio_value)

print(f'Number of months: {len(portfolio_history)}')
print(f'Final value: {current_portfolio_value:,.2f}')
total_contributions = INITIAL_CAPITAL + MONTHLY_CONTRIBUTION * total_months
print(f'Our paid contributions: {total_contributions:,.2f}')
