from core.data_loader import load_data
from core.portfolio_math import (
    get_selected_returns,
    calculate_covariance_matrix
)

from strategies.min_volatility import optimize


data = load_data()

returns_df = get_selected_returns(
    data["returns_matrix"],
    ["SPY", "AGG", "GLD"]
)

covariance_matrix = calculate_covariance_matrix(
    returns_df
)

weights = optimize(
    covariance_matrix.values
)

print("\nMinimum Volatility Weights")
print(weights)

print("\nPercentage Weights")
print(weights * 100)

print("\nWeight Sum")
print(weights.sum())