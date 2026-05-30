from core.data_loader import load_data
from core.portfolio_math import (
    get_selected_returns,
    calculate_covariance_matrix
)

from strategies.max_sharpe import optimize


data = load_data()

returns_df = get_selected_returns(
    data["returns_matrix"],
    ["IEFA", "GLD", "AGG", "VEA", "SPY"]
)

expected_returns = returns_df.mean().values

covariance_matrix = calculate_covariance_matrix(
    returns_df
)

weights = optimize(
    expected_returns,
    covariance_matrix.values
)

print("\nExpected Returns")
print(expected_returns)

print("\nMaximum Sharpe Weights")
print(weights)

print("\nPercentage Weights")
print(weights * 100)

print("\nWeight Sum")
print(weights.sum())