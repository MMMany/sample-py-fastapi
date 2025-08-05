from fastapi import APIRouter
from .routes import sample

router = APIRouter()

router.include_router(sample.router, prefix="/sample", tags=["sample"])
