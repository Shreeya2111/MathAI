from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.routes.math_routes import router as math_router

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Backend API for a Gemma-powered mobile math tutor app."
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For MVP only. Restrict this later in production.
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(math_router, prefix="/api/math", tags=["Math Tutor"])


@app.get("/")
def root():
    return {
        "message": "Gemma Math Tutor Backend is running",
        "version": settings.APP_VERSION
    }


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "backend": settings.GEMMA_BACKEND
    }