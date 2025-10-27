import os
from fastapi import APIRouter

router = APIRouter()

@router.get("/health", tags=["public"])
def health_check():
    return {
        "status": "ok",
        "environment": os.getenv("ENVIRONMENT", "development"),
        "version": os.getenv("API_VERSION", "0.0.1"),
    }
