"""
Dataset loading utilities -- wraps torch Dataset / tf.data / plain
file-walking depending on the project's framework.
"""
from pathlib import Path
from app.config import settings


def list_raw_files(extension: str = "*.jpg"):
    return list(Path(settings.RAW_DATA_DIR).rglob(extension))
