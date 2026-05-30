from app.strategies.equal_weight import (
    optimize as equal_weight_optimizer
)

from app.strategies.risk_parity import (
    optimize as risk_parity_optimizer
)

from app.strategies.min_volatility import (
    optimize as min_volatility_optimizer
)

from app.strategies.max_sharpe import (
    optimize as max_sharpe_optimizer
)

from app.strategies.min_drawdown import (
    optimize as min_drawdown_optimizer
)


def get_optimizer(strategy: str):
    strategy = strategy.upper()

    optimizers = {
        "EQUAL_WEIGHT": equal_weight_optimizer,
        "RISK_PARITY": risk_parity_optimizer,
        "MIN_VOLATILITY": min_volatility_optimizer,
        "MAX_SHARPE": max_sharpe_optimizer,
        "MIN_DRAWDOWN": min_drawdown_optimizer,
    }

    if strategy not in optimizers:
        raise ValueError(
            f"Unsupported strategy: {strategy}"
        )

    return optimizers[strategy]