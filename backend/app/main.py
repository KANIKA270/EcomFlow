from fastapi import FastAPI

app = FastAPI(
    title="EcomFlow API",
    description="AI-powered Business Communication and Automation Platform",
    version="0.1.0"
)

@app.get("/")
def home():
    return {
        "platform": "EcomFlow",
        "message": "Every Conversation Moves Business Forward.",
        "status": "running",
        "version": "0.1.0"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "EcomFlow Backend"
    }
}
