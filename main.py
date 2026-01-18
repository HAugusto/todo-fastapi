from fastapi import FastAPI
from app.routers import list_router

app = FastAPI(
    title="Todo FastAPI - Listas",
    description="API simples de listas (em memória por enquanto)",
    version="0.1.0"
)

app.include_router(list_router.router)