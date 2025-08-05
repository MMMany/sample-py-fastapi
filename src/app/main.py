from .config import settings
from fastapi import FastAPI
from app.api.v1.router import router as v1_router

app = FastAPI(title="FastAPI Backend Template")
app.include_router(v1_router, prefix="/api/v1")

print(settings.model_dump())
