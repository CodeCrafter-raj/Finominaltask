from core.data_loader import load_data
from core.portfolio_math import (
    get_selected_returns,
    calculate_covariance_matrix,
    portfolio_volatility_from_covariance
)

import numpy as np


data = load_data()

returns_df = get_selected_returns(
    data["returns_matrix"],
    ["VEA", "AGG"]
)

covariance_matrix = calculate_covariance_matrix(
    returns_df
)

weights = np.array([
    0.25,
    0.75
])

volatility = portfolio_volatility_from_covariance(
    weights,
    covariance_matrix
)

print(volatility)