from fastapi import FastAPI

from app.api.routers.health import router as health_router
from app.api.routers.videos import router as video_router

def create_app() -> FastAPI:
    app = FastAPI(title="ChessAI HDS API")
    app.include_router(health_router)
    app.include_router(video_router)
    return app


app = create_app()




