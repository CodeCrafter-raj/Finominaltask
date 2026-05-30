from core.data_loader import load_data
from core.portfolio_math import (
    get_selected_returns,
    calculate_covariance_matrix,
)

data = load_data()

returns_matrix = data["returns_matrix"]

selected_returns = get_selected_returns(
    returns_matrix,
    ["SPY", "AGG", "GLD"]
)

print("\nSelected Returns Shape")
print(selected_returns.shape)

covariance_matrix = calculate_covariance_matrix(
    selected_returns
)

print("\nCovariance Matrix")
print(covariance_matrix)

def portfolio_volatility_from_covariance(
    weights,
    covariance_matrix
):
    """
    Portfolio volatility.
    """

    return (
        weights.T
        @ covariance_matrix
        @ weights
    ) ** 0.5