from pydantic import BaseModel
from typing import List, Optional


class PortfolioAsset(BaseModel):
    ticker: str
    weight: float


class Constraints(BaseModel):
    min_weight: Optional[float] = None
    max_weight: Optional[float] = None
    min_cagr: Optional[float] = None
    min_dividend_yield: Optional[float] = None
    max_drawdown: Optional[float] = None


class OptimizationRequest(BaseModel):
    strategy: str
    portfolio: List[PortfolioAsset]
    constraints: Optional[Constraints] = None