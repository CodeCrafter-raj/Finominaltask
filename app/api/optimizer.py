from fastapi import APIRouter

from app.schemas.request import OptimizationRequest

from app.core.data_loader import load_data
from app.core.portfolio_math import (
    get_selected_returns,
    calculate_covariance_matrix
)

from app.strategies.equal_weight import (
    optimize as equal_weight
)

from app.strategies.risk_parity import (
    optimize as risk_parity
)

from app.strategies.min_volatility import (
    optimize as min_volatility
)

from app.strategies.max_sharpe import (
    optimize as max_sharpe
)

from app.strategies.min_drawdown import (
    optimize as min_drawdown
)

router = APIRouter()


@router.post("/optimize")
def optimize_portfolio(
    request: OptimizationRequest
):

    data = load_data()

    tickers = [
        asset.ticker
        for asset in request.portfolio
    ]

    available_tickers = set(
        data["returns_matrix"].columns
    )

    invalid_tickers = [
        ticker
        for ticker in tickers
        if ticker not in available_tickers
    ]

    if invalid_tickers:
        return {
            "error": (
                "Invalid ticker(s): "
                + ", ".join(invalid_tickers)
            )
        }

    current_weights = {
        asset.ticker: asset.weight
        for asset in request.portfolio
    }

    strategy = request.strategy.upper()

    min_weight = 0.0
    max_weight = 1.0

    if request.constraints:

        if request.constraints.min_weight is not None:
            min_weight = (
                request.constraints.min_weight
                / 100
            )

        if request.constraints.max_weight is not None:
            max_weight = (
                request.constraints.max_weight
                / 100
            )

    if strategy == "EQUAL_WEIGHT":

        optimized_weights = equal_weight(
            request.portfolio
        )

    else:

        returns_df = get_selected_returns(
            data["returns_matrix"],
            tickers
        )

        covariance_matrix = (
            calculate_covariance_matrix(
                returns_df
            )
        )

        if strategy == "RISK_PARITY":

            weights = risk_parity(
                covariance_matrix.values,
                min_weight,
                max_weight
            )

        elif strategy == "MIN_VOLATILITY":

            weights = min_volatility(
                covariance_matrix.values,
                min_weight,
                max_weight
            )

        elif strategy == "MAX_SHARPE":

            expected_returns = (
                returns_df.mean().values
            )

            weights = max_sharpe(
                expected_returns,
                covariance_matrix.values,
                min_weight,
                max_weight
            )

        elif strategy == "MIN_DRAWDOWN":

            weights = min_drawdown(
                returns_df,
                min_weight,
                max_weight
            )

        else:
            return {
                "error":
                f"Unsupported strategy: {strategy}"
            }

        optimized_weights = {}

        for ticker, weight in zip(
            tickers,
            weights
        ):
            optimized_weights[ticker] = round(
                weight * 100,
                2
            )

    fund_info = data["fund_info"]

    allocation_changes = []

    for ticker in tickers:

        fund_row = fund_info[
            fund_info["ticker"] == ticker
        ]

        security_name = (
            fund_row["fund_name"]
            .iloc[0]
        )

        current_weight = (
            current_weights[ticker]
        )

        optimized_weight = (
            optimized_weights[ticker]
        )

        allocation_changes.append(
            {
                "ticker": ticker,
                "security_name":
                security_name,
                "current_weight":
                current_weight,
                "optimized_weight":
                optimized_weight,
                "change": round(
                    optimized_weight
                    - current_weight,
                    2
                )
            }
        )

    return {
        "optimization_strategy":
        strategy,

        "allocation_changes":
        allocation_changes
    }