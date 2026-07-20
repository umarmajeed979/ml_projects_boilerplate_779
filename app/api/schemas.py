"""
Pydantic request/response contracts. Keep these separate from the
model's internal data structures (in core/) so the API shape doesn't
change just because the model architecture changes.
"""
from pydantic import BaseModel
from typing import List, Optional


class PredictionResult(BaseModel):
    label: str
    confidence: float


class PredictResponse(BaseModel):
    predictions: List[PredictionResult]
    inference_time_ms: float
    model_version: str


class HealthResponse(BaseModel):
    status: str
    model_loaded: bool
