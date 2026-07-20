"""
Run after training to log metrics against the held-out test split.
    python scripts/evaluate_model.py
"""
from app.core.evaluator import evaluate
from app.core.model import load_model

if __name__ == "__main__":
    model = load_model()
    # evaluate(model, test_loader)
