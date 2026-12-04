import numpy as np
import pandas as pd

np.random.seed(33)

pd.set_option("display.float_format", "{:,.2f}".format)

INITIAL_CAPITAL = 100_000
MONTHLY_CONTRIBUTION = 1_000
INVESTMENT_HORIZON_YEARS = 20
EXPECTED_ANNUAL_RETURN = 0.09
ANNUAL_VOLATILITY = 0.15
NUMBER_OF_SIMULATIONS = 10_000

total_months = INVESTMENT_HORIZON_YEARS * 12
monthly_expected_return = (1 + EXPECTED_ANNUAL_RETURN) ** (1 / 12) - 1
monthly_volatility = ANNUAL_VOLATILITY / np.sqrt(12)

all_simulations = []
for _ in range(NUMBER_OF_SIMULATIONS):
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
    all_simulations.append(portfolio_history)

simulations_df = pd.DataFrame(all_simulations).T

print(simulations_df.shape)
final_portfolio_values = simulations_df.iloc[-1]
print(final_portfolio_values.describe())
