from fastapi import FastAPI

from app.core.config import settings
from app.core.logger import get_logger
from app.api.recipes import router as recipes_router
from app.api.voice import router as voice_router
from app.core.container import container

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
    try:
        if hasattr(container, "session_manager") and container.session_manager is not None:
            container.session_manager.load_from_disk()
    except Exception as exc:
        logger.exception("Failed to load sessions from disk: %s", exc)


@app.on_event("shutdown")
def shutdown():
    try:
        if hasattr(container, "session_manager") and container.session_manager is not None:
            container.session_manager.save_to_disk()
    except Exception as exc:
        logger.exception("Failed to save sessions to disk: %s", exc)