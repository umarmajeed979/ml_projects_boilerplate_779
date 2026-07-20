"""
Inference logic. This is the ONE place that turns raw bytes into a
prediction. routes.py calls this and nothing else -- keeps the API
layer swappable (FastAPI today, could be a CLI or Streamlit call
tomorrow) without touching model code.
"""
import time
import json

from app.config import settings
from app.core.model import get_model
from app.utils.image_utils import preprocess_image
from app.api.schemas import PredictResponse, PredictionResult


class Predictor:
    def __init__(self):
        self.model = get_model()
        self.labels = self._load_labels()

    def _load_labels(self):
        try:
            with open(settings.CLASS_LABELS_PATH) as f:
                return json.load(f)
        except FileNotFoundError:
            return {}

    def is_loaded(self) -> bool:
        return self.model is not None

    def predict(self, image_bytes: bytes) -> PredictResponse:
        start = time.perf_counter()

        tensor = preprocess_image(image_bytes)
        # raw_output = self.model(tensor)   # framework-specific call
        # predictions = self._postprocess(raw_output)
        predictions = [PredictionResult(label="placeholder", confidence=0.0)]

        elapsed_ms = (time.perf_counter() - start) * 1000
        return PredictResponse(
            predictions=predictions,
            inference_time_ms=round(elapsed_ms, 2),
            model_version=settings.VERSION,
        )
