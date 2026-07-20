"""
Turns raw dataset files into the processed/train|validation|test
split. Run once via scripts/prepare_data.py, not at request time.
"""
from app.utils.logger import get_logger

logger = get_logger(__name__)


def build_splits(raw_dir: str, processed_dir: str, val_ratio: float = 0.15, test_ratio: float = 0.15):
    logger.info(f"Splitting {raw_dir} -> {processed_dir}")
    # project-specific split logic
    pass
