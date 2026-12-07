
from fastapi import APIRouter, HTTPException
from sqlalchemy import text

from app.Core.database import engine

router = APIRouter(prefix="/health", tags=["Health"])


@router.get("/")
def health_check():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "database": "connected"
        }

    except Exception:
        raise HTTPException(
            status_code=503,
            detail={
                "status": "unhealthy",
                "database": "disconnected"
            }
        )
