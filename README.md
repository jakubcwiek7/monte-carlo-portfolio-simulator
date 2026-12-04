# Monte Carlo Portfolio Simulator

A Python-based quantitative finance tool that simulates long-term portfolio growth under Dollar-Cost Averaging (DCA) using Monte Carlo methods. The simulator models 10,000 stochastic market scenarios over a 20-year investment horizon to evaluate expected wealth accumulation, tail risk, and the probability of reaching a financial target.

## Key Assumptions & Methodology

- **Initial Capital:** \$100,000.00
- **Monthly Contribution (DCA):** \$1,000.00
- **Investment Horizon:** 20 years (240 monthly periods)
- **Expected Annual Return:** 9.0% (converted to geometric monthly return: $(1 + r_{annual})^{1/12} - 1$)
- **Annual Volatility:** 15.0% (scaled to monthly volatility: $\sigma_{annual} / \sqrt{12}$)
- **Number of Simulations:** 10,000 independent paths (seeded with `np.random.seed(33)` for reproducibility)
- **Target Wealth:** \$1,000,000.00

Monthly returns are modeled as independent and identically distributed (i.i.d.) random variables drawn from a normal distribution.

## Simulation Results

Based on 10,000 simulated market trajectories, the portfolio achieves the following outcomes after 20 years:

| Metric | Value |
| :--- | :--- |
| **Total Invested Capital** | \$340,000.00 |
| **Mean Final Portfolio Value** | \$1,189,361.84 |
| **Median Final Portfolio Value (50th Percentile)** | \$1,015,817.02 |
| **10th Percentile (Pessimistic Scenario)** | \$526,558.05 |
| **90th Percentile (Optimistic Scenario)** | \$2,036,875.87 |
| **Probability of Reaching Target (\$1,000,000)** | 51.36% |
| **Probability of Nominal Loss (< \$340,000)** | 1.38% |

## Visualizations

### Portfolio Trajectories Over Time
Sample of 100 simulated paths alongside the median trajectory, 10th/90th percentile confidence bands, and the target wealth threshold:

![Monte Carlo Trajectories](monte_carlo_trajectories.png)

### Final Portfolio Value Distribution
Distribution of terminal wealth across all 10,000 simulations, illustrating right-skewness driven by compounding returns:

![Final Portfolio Distribution](final_portfolio_distribution.png)

## Project Structure

```text
monte-carlo-portfolio-simulator/
├── simulator.py                      # Main simulation, statistical analysis, and plotting script
├── requirements.txt                  # Python dependencies
├── monte_carlo_trajectories.png      # Generated trajectories plot
├── final_portfolio_distribution.png  # Generated histogram plot
└── README.md                         # Project documentation
```

## How to Run

1. Clone the repository:
   ```bash
   git clone [https://github.com/jakubcwiek7/monte-carlo-portfolio-simulator.git](https://github.com/jakubcwiek7/monte-carlo-portfolio-simulator.git)
   cd monte-carlo-portfolio-simulator
   ```

2. Install required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the simulation:
   ```bash
   python simulator.py
   ```