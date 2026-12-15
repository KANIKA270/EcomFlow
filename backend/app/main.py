from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.core.config import settings
from app.api.routes.auth import router as auth_router
from app.api.routes.employees import router as employees_router

app = FastAPI(
    title=settings.APP_NAME + " API",
    description=settings.APP_DESCRIPTION,
    version=settings.APP_VERSION
)

STATIC_DIR = Path(__file__).parent / "static"

app.mount(
    "/static",
    StaticFiles(directory=STATIC_DIR),
    name="static"
)


@app.get("/", include_in_schema=False)
def dashboard():
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/api")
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


app.include_router(auth_router)
app.include_router(employees_router)
