"""
Identical in every project. Import get_logger(__name__) anywhere
instead of print() -- gives consistent formatting + log level
control via .env across the whole portfolio.
"""
import logging
import sys
from app.config import settings


def setup_logging():
    logging.basicConfig(
        level=getattr(logging, settings.LOG_LEVEL.upper(), logging.INFO),
        format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler("logs/app.log"),
        ],
    )


def get_logger(name: str) -> logging.Logger:
    return logging.getLogger(name)
