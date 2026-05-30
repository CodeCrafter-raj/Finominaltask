import numpy as np
from scipy.optimize import minimize


def optimize(covariance_matrix,min_weight=0.0,
    max_weight=1.0):
    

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

    def risk_contribution(weights):
        portfolio_vol = portfolio_volatility(
            weights
        )

        marginal_risk = (
            covariance_matrix
            @ weights
        ) / portfolio_vol

        return (
            weights
            * marginal_risk
        )

    def objective(weights):
        rc = risk_contribution(
            weights
        )

        target_rc = (
            np.sum(rc)
            / num_assets
        )

        value = 1_000_000 * np.sum(
        (rc - target_rc) ** 2
        )

        # print(
        #     f"Weights: {weights} | Objective: {value}"
        # )

        return value

    result = minimize(
        objective,
        initial_weights,
        method="SLSQP",
        bounds=bounds,
        constraints=constraints,
        options={
            #"disp": True,
            "maxiter": 500
        }
    )

    # print("\nOptimization Success:", result.success)
    # print("Message:", result.message)
    # print("Objective Value:", result.fun)

    return result.x