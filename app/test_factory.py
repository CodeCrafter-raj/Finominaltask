from core.optimizer_factory import get_optimizer

strategies = [
    "EQUAL_WEIGHT",
    "RISK_PARITY",
    "MIN_VOLATILITY",
    "MAX_SHARPE"
]

for strategy in strategies:
    optimizer = get_optimizer(strategy)
    print(strategy, "->", optimizer.__name__)