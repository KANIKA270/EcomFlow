
from fastapi import FastAPI
from app.core.config import settings

app = FastAPI(
    title=settings.APP_NAME + " API",
    description=settings.APP_DESCRIPTION,
    version=settings.APP_VERSION
)


@app.get("/")
def home():
    return {
        "platform": settings.APP_NAME,
        "message": "Every Conversation Moves Business Forward.",
        "status": "running",
        "version": settings.APP_VERSION
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": settings.APP_NAME
    }
