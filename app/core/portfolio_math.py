import numpy as np


def get_selected_returns(
    returns_matrix,
    tickers
):
    """
    Returns only the selected tickers
    and removes rows with missing values.
    """

    return returns_matrix[
        tickers
    ].dropna()


def calculate_covariance_matrix(
    returns_df
):
    """
    Covariance matrix of returns.
    """

    return returns_df.cov()


def portfolio_volatility(
    weights,
    covariance_matrix
):
    """
    Portfolio standard deviation.
    """

    return np.sqrt(
        weights.T @ covariance_matrix @ weights
    )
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