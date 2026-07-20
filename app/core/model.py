"""
Model loading and lifecycle. Swap the framework-specific bits
(torch.load / tf.keras.models.load_model / cv2.CascadeClassifier)
per project -- the load_model() contract stays the same so
predictor.py never needs to change.
"""
from app.config import settings
from app.utils.logger import get_logger

logger = get_logger(__name__)

_model = None


def load_model():
    """Load once, cache in module state. Called at app startup."""
    global _model
    if _model is None:
        logger.info(f"Loading model from {settings.MODEL_PATH}")
        # Example (PyTorch):
        # import torch
        # _model = torch.load(settings.MODEL_PATH, map_location=settings.DEVICE)
        # _model.eval()
        #
        # Example (TensorFlow):
        # import tensorflow as tf
        # _model = tf.keras.models.load_model(settings.MODEL_PATH)
        #
        # Example (OpenCV cascade):
        # import cv2
        # _model = cv2.CascadeClassifier(settings.MODEL_PATH)
        pass
    return _model


def get_model():
    return _model if _model is not None else load_model()
