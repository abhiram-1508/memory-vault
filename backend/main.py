from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os
from pathlib import Path

from app.core.config import settings
from app.api.v1.api import api_router
from app.core.security import get_current_active_user

# Create necessary directories
os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
os.makedirs(settings.THUMBNAIL_DIR, exist_ok=True)

app = FastAPI(
    title="Memory Vault API",
    description="API for Personal Notes Memory Vault",
    version="1.0.0",
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# Set up CORS
if settings.BACKEND_CORS_ORIGINS:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[str(origin) for origin in settings.BACKEND_CORS_ORIGINS],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

# Mount static files
app.mount(
    "/uploads",
    StaticFiles(directory=settings.UPLOAD_DIR),
    name="uploads"
)
app.mount(
    "/thumbnails",
    StaticFiles(directory=settings.THUMBNAIL_DIR),
    name="thumbnails"
)

# Include API router
app.include_router(
    api_router,
    prefix=settings.API_V1_STR,
    dependencies=[Depends(get_current_active_user)]
)

@app.get("/")
async def root():
    return {"message": "Welcome to Memory Vault API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
