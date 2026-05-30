from fastapi import FastAPI
from app.api.optimizer import router

app = FastAPI(
    title="Finominal Portfolio Optimizer"
)

app.include_router(router)