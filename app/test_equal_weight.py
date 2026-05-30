from schemas.request import PortfolioAsset
from strategies.equal_weight import optimize


portfolio = [
    PortfolioAsset(
        ticker="IEFA",
        weight=25
    ),
    PortfolioAsset(
        ticker="SPY",
        weight=75
    )
]

result = optimize(portfolio)

print(result)