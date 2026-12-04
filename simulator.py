import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

np.random.seed(33)

pd.set_option("display.float_format", "{:,.2f}".format)

INITIAL_CAPITAL = 100_000
MONTHLY_CONTRIBUTION = 1_000
INVESTMENT_HORIZON_YEARS = 20
EXPECTED_ANNUAL_RETURN = 0.09
ANNUAL_VOLATILITY = 0.15
NUMBER_OF_SIMULATIONS = 10_000
TARGET_WEALTH = 1_000_000
SAMPLE_PATHS_TO_PLOT = 100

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

print(f"Probability of reaching target wealth: {prob_reaching_target:.2%}")
print(f"Probability of loss: {prob_of_loss:.2%}")
print(f"Total invested capital: ${total_invested_capital:,.2f}")
print(f"Mean final portfolio value: ${mean_final_value:,.2f}")
print(f"10th percentile final portfolio value: ${percentile_10:,.2f}")
print(f"Median final portfolio value: ${median_final_value:,.2f}")  
print(f"90th percentile final portfolio value: ${percentile_90:,.2f}")  

median_trajectory = simulations_df.median(axis=1)
lower_bound_trajectory = simulations_df.quantile(0.1, axis=1)
upper_bound_trajectory = simulations_df.quantile(0.9, axis=1)

plt.figure(figsize=(10, 6))
plt.plot(simulations_df.iloc[:, :SAMPLE_PATHS_TO_PLOT], color="gray", 
                            alpha=0.12, linewidth=0.8)
plt.plot(median_trajectory, linewidth=2.5, color="black", label="Median")
plt.plot(lower_bound_trajectory, linestyle="--",
                            label="10th Percentile", color="red")
plt.plot(upper_bound_trajectory, linestyle="--",
                            label="90th Percentile", color="green")
plt.axhline(y=TARGET_WEALTH, color="black", linestyle=":", 
                            label="Target Wealth")
plt.gca().yaxis.set_major_formatter("${x:,.0f}")
plt.title("Monte Carlo Simulation of Portfolio Performance")
plt.xlabel("Months")
plt.ylabel("Portfolio Value")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("monte_carlo_trajectories.png", dpi=300)

plt.figure(figsize=(10, 6))
plt.hist(final_portfolio_values, bins=50, edgecolor="black", alpha=0.75)
plt.axvline(x=total_invested_capital, color="green", linestyle="--",
            label="Total Invested Capital")
plt.axvline(x=median_final_value, color="yellow", linestyle="-",
            label="Median Final Value")
plt.axvline(x=TARGET_WEALTH, color="red", linestyle=":", 
            label="Target Wealth")
plt.gca().xaxis.set_major_formatter("${x:,.0f}")
plt.title("Distribution of Final Portfolio Values")
plt.xlabel("Portfolio Value")
plt.ylabel("Frequency")
plt.legend()
plt.tight_layout()
plt.savefig("final_portfolio_distribution.png", dpi=300)
plt.show()