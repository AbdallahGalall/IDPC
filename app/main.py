
from fastapi import FastAPI

from app.Core.lifespan import lifespan
from app.Routers.health import router as health_router


app = FastAPI(
    title="IDBC API",
    lifespan=lifespan
)

app.include_router(health_router)
