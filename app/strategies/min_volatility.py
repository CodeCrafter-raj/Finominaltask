import numpy as np
from scipy.optimize import minimize


def optimize(covariance_matrix,min_weight=0.0,
    max_weight=1.0):
    """
    Minimum Volatility Portfolio
    """

    num_assets = len(covariance_matrix)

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

    def portfolio_volatility(weights):
        return np.sqrt(
            weights.T
            @ covariance_matrix
            @ weights
        )

    result = minimize(
        portfolio_volatility,
        initial_weights,
        method="SLSQP",
        bounds=bounds,
        constraints=constraints,
        options={
            "maxiter": 500
        }
    )

    return result.x