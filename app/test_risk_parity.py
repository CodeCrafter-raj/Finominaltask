import numpy as np
from core.data_loader import load_data
from core.portfolio_math import (
    get_selected_returns,
    calculate_covariance_matrix
)

from strategies.risk_parity import optimize


data = load_data()

returns_df = get_selected_returns(
    data["returns_matrix"],
    ["VEA", "AGG"]
)

covariance_matrix = calculate_covariance_matrix(
    returns_df
)

print("\nCovariance Matrix")
print(covariance_matrix)



test_weights = np.array([
    0.5,
    0.5
])

portfolio_vol = np.sqrt(
    test_weights.T
    @ covariance_matrix.values
    @ test_weights
)

marginal_contribution = (
    covariance_matrix.values
    @ test_weights
) / portfolio_vol

risk_contribution = (
    test_weights
    * marginal_contribution
)

print("\nRisk Contribution @ 50/50")
print(risk_contribution)

print("\nTotal Risk")
print(np.sum(risk_contribution))

test_weights = np.array([
    0.20,
    0.80
])

portfolio_vol = np.sqrt(
    test_weights.T
    @ covariance_matrix.values
    @ test_weights
)

marginal_contribution = (
    covariance_matrix.values
    @ test_weights
) / portfolio_vol

risk_contribution = (
    test_weights
    * marginal_contribution
)

print("\nRisk Contribution @ 20/80")
print(risk_contribution)

target = np.sum(risk_contribution) / 2

objective_20_80 = np.sum(
    (risk_contribution - target) ** 2
)

print("\nObjective @ 20/80")
print(objective_20_80)

test_weights = np.array([
    0.50,
    0.50
])

portfolio_vol = np.sqrt(
    test_weights.T
    @ covariance_matrix.values
    @ test_weights
)

marginal_contribution = (
    covariance_matrix.values
    @ test_weights
) / portfolio_vol

risk_contribution = (
    test_weights
    * marginal_contribution
)

target = np.sum(risk_contribution) / 2

objective_50_50 = np.sum(
    (risk_contribution - target) ** 2
)

print("\nObjective @ 50/50")
print(objective_50_50)

weights = optimize(
    covariance_matrix.values
)

print("\nRisk Parity Weights")
print(weights)

print("\nPercentage Weights")
print(weights * 100)