from fastapi import FastAPI

from app.core.config import settings
from app.core.logger import get_logger
from app.api.recipes import router as recipes_router
from app.api.voice import router as voice_router

logger = get_logger(__name__)

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
)

# Routers
app.include_router(recipes_router)
app.include_router(voice_router)

@app.get("/")
def root():
    logger.info("Root endpoint called")
    return {
        "application": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "status": "running",
    }


@app.get("/health")
def health():
    logger.info("Health check called")
    return {
        "status": "healthy",
    }


@app.on_event("startup")
def startup():
    logger.info("Kitchen Assistant backend started")