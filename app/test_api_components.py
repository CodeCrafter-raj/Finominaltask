from app.core.data_loader import load_data
from app.core.portfolio_math import (
    get_selected_returns,
    calculate_covariance_matrix
)

from app.strategies.risk_parity import optimize as risk_parity
from app.strategies.min_volatility import optimize as min_volatility
from app.strategies.max_sharpe import optimize as max_sharpe


data = load_data()

tickers = [
    "SPY",
    "AGG",
    "GLD"
]

returns_df = get_selected_returns(
    data["returns_matrix"],
    tickers
)

covariance_matrix = calculate_covariance_matrix(
    returns_df
)

expected_returns = (
    returns_df.mean()
    .values
)

print("\nRisk Parity")
print(
    risk_parity(
        covariance_matrix.values
    )
)

print("\nMin Volatility")
print(
    min_volatility(
        covariance_matrix.values
    )
)

print("\nMax Sharpe")
print(
    max_sharpe(
        expected_returns,
        covariance_matrix.values
    )
)