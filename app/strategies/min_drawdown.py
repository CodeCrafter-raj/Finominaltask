import numpy as np
from scipy.optimize import minimize


def optimize(returns_df,min_weight=0.0,
    max_weight=1.0):
    """
    Minimize Maximum Historical Drawdown
    """

    num_assets = len(returns_df.columns)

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

    def max_drawdown(weights):

        portfolio_returns = (
            returns_df.values @ weights
        )

        cumulative_returns = np.cumprod(
            1 + portfolio_returns
        )

        running_max = np.maximum.accumulate(
            cumulative_returns
        )

        drawdowns = (
            cumulative_returns
            - running_max
        ) / running_max

        return abs(
            np.min(drawdowns)
        )

    result = minimize(
        max_drawdown,
        initial_weights,
        method="SLSQP",
        bounds=bounds,
        constraints=constraints,
        options={
            "maxiter": 500
        }
    )

    return result.x