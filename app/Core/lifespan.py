
from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy import text

from app.Core.database import engine


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Application startup
    print("Starting application...")

    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        print("Database connection established successfully!")

    except Exception as e:
        print(f"Database connection failed: {e}")
        raise

    yield

    # Application shutdown
    print("Shutting down application...")
    engine.dispose()
    print("Database connections closed.")
