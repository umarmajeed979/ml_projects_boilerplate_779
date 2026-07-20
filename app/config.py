"""
Single source of truth for config. No hardcoded values anywhere else
in the codebase -- everything that can change between projects or
environments (model path, thresholds, dataset dir) lives here and is
read from .env.
"""
from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    # --- identity (change per project) ---
    PROJECT_NAME: str = "project-name"
    VERSION: str = "0.1.0"
    DESCRIPTION: str = "One-line description of what this project does."

    # --- paths ---
    MODEL_PATH: str = "data/models/model_final.pt"
    CLASS_LABELS_PATH: str = "data/models/class_labels.json"
    RAW_DATA_DIR: str = "data/raw"
    PROCESSED_DATA_DIR: str = "data/processed"

    # --- inference ---
    CONFIDENCE_THRESHOLD: float = 0.5
    DEVICE: str = "cpu"  # "cuda" if available, set at runtime in predictor.py

    # --- api ---
    CORS_ORIGINS: List[str] = ["*"]
    MAX_UPLOAD_SIZE_MB: int = 10

    # --- logging ---
    LOG_LEVEL: str = "INFO"

    class Config:
        env_file = ".env"


settings = Settings()
