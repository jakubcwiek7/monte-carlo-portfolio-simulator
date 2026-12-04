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
TARGET_WEALTH = 1_000_000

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

final_portfolio_values = simulations_df.iloc[-1]

total_invested_capital = INITIAL_CAPITAL + MONTHLY_CONTRIBUTION * total_months
mean_final_value = final_portfolio_values.mean()
percentile_10 = final_portfolio_values.quantile(0.1)
median_final_value = final_portfolio_values.median()
percentile_90 = final_portfolio_values.quantile(0.9)

prob_reaching_target = (final_portfolio_values >= TARGET_WEALTH).mean() 
prob_of_loss = (final_portfolio_values < total_invested_capital).mean() 

print(f"Probability of reaching target wealth: {prob_reaching_target:.2f}")
print(f"Probability of loss: {prob_of_loss:.2f}")
print(f"Total invested capital: ${total_invested_capital:,.2f}")
print(f"Mean final portfolio value: ${mean_final_value:,.2f}")
print(f"10th percentile final portfolio value: ${percentile_10:,.2f}")
print(f"Median final portfolio value: ${median_final_value:,.2f}")  
print(f"90th percentile final portfolio value: ${percentile_90:,.2f}")  