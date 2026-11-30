
from fastapi import FastAPI

from backend.routes.audio import router as audio_router
from backend.routes.video import router as video_router
from backend.routes.news import router as news_router


app = FastAPI(
    title="CYBERSHIELD AI",
    description="AI Based Cybercrime Detection and Assistance Platform",
    version="1.0.0"
)


# Audio API
app.include_router(
    audio_router,
    prefix="/api/v1/audio",
    tags=["Audio"]
)


# Video API
app.include_router(
    video_router,
    prefix="/api/v1/video",
    tags=["Video"]
)


# Fake News API
app.include_router(
    news_router,
    prefix="/api/v1/news",
    tags=["Fake News"]
)


@app.get("/")
def home():
    return {
        "message": "Welcome to CYBERSHIELD AI Backend",
        "status": "Running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "backend": "online"
    }
