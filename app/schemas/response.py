from pydantic import BaseModel
from typing import List


class AllocationChange(BaseModel):
    ticker: str
    security_name: str
    current_weight: float
    optimized_weight: float
    change: float


class OptimizationResponse(BaseModel):
    optimization_strategy: str
    allocation_changes: List[AllocationChange]