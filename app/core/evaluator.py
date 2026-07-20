"""
Offline evaluation (accuracy, mAP, IoU, confusion matrix -- whichever
fits the project). Run via scripts/evaluate_model.py, not part of the
live API.
"""
from app.utils.logger import get_logger

logger = get_logger(__name__)


def evaluate(model, test_loader) -> dict:
    """Return a dict of metric_name -> value. Log + return, don't print."""
    metrics = {}
    # project-specific evaluation loop here
    logger.info(f"Evaluation results: {metrics}")
    return metrics
