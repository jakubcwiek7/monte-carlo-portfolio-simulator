import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

INITIAL_CAPITAL = 100_000
MONTHLY_CONTRIBUTION = 1_000
INVESTMENT_HORIZON_YEARS = 20
EXPECTED_ANNUAL_RETURN = 0.09
ANNUAL_VOLATILITY = 0.15
NUMBER_OF_SIMULATIONS = 10_000
TARGET_WEALTH = 1_000_000
SAMPLE_PATHS_TO_PLOT = 100


def run_monte_carlo_simulation(
    initial_capital: float,
    monthly_contribution: float,
    years: int,
    annual_return: float,
    annual_volatility: float,
    num_simulations: int,
) -> pd.DataFrame:
    """Run Monte Carlo simulations and return portfolio paths DataFrame."""
    total_months = years * 12
    monthly_expected_return = (1 + annual_return) ** (1 / 12) - 1
    monthly_volatility = annual_volatility / np.sqrt(12)

    all_simulations = []
    for _ in range(num_simulations):
        monthly_returns = np.random.normal(
            loc=monthly_expected_return,
            scale=monthly_volatility,
            size=total_months,
        )
        current_portfolio_value = initial_capital
        portfolio_history = [current_portfolio_value]
        for monthly_return in monthly_returns:
            current_portfolio_value *= 1 + monthly_return
            current_portfolio_value += monthly_contribution
            portfolio_history.append(current_portfolio_value)
        all_simulations.append(portfolio_history)

    return pd.DataFrame(all_simulations).T


def analyze_simulation_results(
    simulations_df: pd.DataFrame,
    initial_capital: float,
    monthly_contribution: float,
    years: int,
    target_wealth: float,
) -> tuple[float, float]:
    """Calculate risk metrics, print summary, and return key stats."""
    total_months = years * 12
    final_portfolio_values = simulations_df.iloc[-1]

    total_invested_capital = (
        initial_capital + monthly_contribution * total_months
    )
    mean_final_value = final_portfolio_values.mean()
    percentile_10 = final_portfolio_values.quantile(0.1)
    median_final_value = final_portfolio_values.median()
    percentile_90 = final_portfolio_values.quantile(0.9)

    prob_reaching_target = (final_portfolio_values >= target_wealth).mean()
    prob_of_loss = (final_portfolio_values < total_invested_capital).mean()

    print(
        f"Probability of reaching target wealth: "
        f"{prob_reaching_target:.2%}"
    )
    print(f"Probability of loss: {prob_of_loss:.2%}")
    print(f"Total invested capital: ${total_invested_capital:,.2f}")
    print(f"Mean final portfolio value: ${mean_final_value:,.2f}")
    print(f"10th percentile final portfolio value: ${percentile_10:,.2f}")
    print(f"Median final portfolio value: ${median_final_value:,.2f}")
    print(f"90th percentile final portfolio value: ${percentile_90:,.2f}")

    return total_invested_capital, median_final_value


def plot_simulation_results(
    simulations_df: pd.DataFrame,
    total_invested_capital: float,
    median_final_value: float,
    target_wealth: float,
    sample_paths: int,
) -> None:
    """Generate and save trajectory and distribution plots as PNG files."""
    final_portfolio_values = simulations_df.iloc[-1]
    median_trajectory = simulations_df.median(axis=1)
    lower_bound_trajectory = simulations_df.quantile(0.1, axis=1)
    upper_bound_trajectory = simulations_df.quantile(0.9, axis=1)

    plt.figure(figsize=(10, 6))
    plt.plot(
        simulations_df.iloc[:, :sample_paths],
        color="gray",
        alpha=0.12,
        linewidth=0.8,
    )
    plt.plot(
        median_trajectory, linewidth=2.5, color="black", label="Median"
    )
    plt.plot(
        lower_bound_trajectory,
        linestyle="--",
        label="10th Percentile",
        color="red",
    )
    plt.plot(
        upper_bound_trajectory,
        linestyle="--",
        label="90th Percentile",
        color="green",
    )
    plt.axhline(
        y=target_wealth,
        color="black",
        linestyle=":",
        label="Target Wealth",
    )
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
    plt.axvline(
        x=total_invested_capital,
        color="red",
        linestyle="--",
        label="Total Invested Capital",
    )
    plt.axvline(
        x=median_final_value,
        color="black",
        linestyle="-",
        label="Median Final Value",
    )
    plt.axvline(
        x=target_wealth,
        color="green",
        linestyle=":",
        label="Target Wealth",
    )
    plt.gca().xaxis.set_major_formatter("${x:,.0f}")
    plt.title("Distribution of Final Portfolio Values")
    plt.xlabel("Portfolio Value")
    plt.ylabel("Frequency")
    plt.legend()
    plt.tight_layout()
    plt.savefig("final_portfolio_distribution.png", dpi=300)
    plt.show()


def main() -> None:
    """Execute the full Monte Carlo portfolio simulation workflow."""
    np.random.seed(33)
    pd.set_option("display.float_format", "{:,.2f}".format)

    simulations_df = run_monte_carlo_simulation(
        initial_capital=INITIAL_CAPITAL,
        monthly_contribution=MONTHLY_CONTRIBUTION,
        years=INVESTMENT_HORIZON_YEARS,
        annual_return=EXPECTED_ANNUAL_RETURN,
        annual_volatility=ANNUAL_VOLATILITY,
        num_simulations=NUMBER_OF_SIMULATIONS,
    )
    total_invested, median_value = analyze_simulation_results(
        simulations_df=simulations_df,
        initial_capital=INITIAL_CAPITAL,
        monthly_contribution=MONTHLY_CONTRIBUTION,
        years=INVESTMENT_HORIZON_YEARS,
        target_wealth=TARGET_WEALTH,
    )
    plot_simulation_results(
        simulations_df=simulations_df,
        total_invested_capital=total_invested,
        median_final_value=median_value,
        target_wealth=TARGET_WEALTH,
        sample_paths=SAMPLE_PATHS_TO_PLOT,
    )


if __name__ == "__main__":
    main()