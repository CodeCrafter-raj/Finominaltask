import numpy as np
from scipy.optimize import minimize


def optimize(expected_returns, covariance_matrix,min_weight=0.0,
    max_weight=1.0):
    """
    Maximum Sharpe Ratio Portfolio

    Assumes risk-free rate = 0
    """

    num_assets = len(expected_returns)

    initial_weights = np.array(
        [1.0 / num_assets] * num_assets
    )

    bounds = [
        (min_weight, max_weight)
        for _ in range(num_assets)
    ]

    constraints = [
        {
            "type": "eq",
            "fun": lambda weights: np.sum(weights) - 1
        }
    ]

    def negative_sharpe_ratio(weights):

        portfolio_return = np.sum(
            expected_returns * weights
        )

        portfolio_volatility = np.sqrt(
            weights.T
            @ covariance_matrix
            @ weights
        )

        sharpe_ratio = (
            portfolio_return
            / portfolio_volatility
        )

        return -sharpe_ratio

    result = minimize(
        negative_sharpe_ratio,
        initial_weights,
        method="SLSQP",
        bounds=bounds,
        constraints=constraints,
        options={
            "maxiter": 500
        }
    )

    return result.x