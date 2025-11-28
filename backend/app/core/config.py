from pydantic_settings import BaseSettings
from typing import List, Optional
from pathlib import Path
import os

class Settings(BaseSettings):
    # Project
    PROJECT_NAME: str = "Memory Vault"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    
    # Security
    SECRET_KEY: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 8  # 8 days
    
    # CORS
    BACKEND_CORS_ORIGINS: List[str] = ["http://localhost:3000"]
    
    # Database
    DATABASE_URL: str
    
    # Vector Database (Qdrant)
    QDRANT_URL: str = "http://localhost:6333"
    QDRANT_COLLECTION: str = "memory_vault"
    
    # OpenAI
    OPENAI_API_KEY: str
    EMBEDDING_MODEL: str = "text-embedding-3-small"
    
    # File Storage
    UPLOAD_DIR: str = str(Path(__file__).parent.parent.parent / "uploads")
    THUMBNAIL_DIR: str = str(Path(__file__).parent.parent.parent / "thumbnails")
    MAX_FILE_SIZE: int = 10 * 1024 * 1024  # 10MB
    ALLOWED_FILE_TYPES: list = ["application/pdf", "text/plain"]
    
    # OCR
    TESSERACT_CMD: str = "tesseract"
    
    class Config:
        case_sensitive = True
        env_file = ".env"

settings = Settings()
