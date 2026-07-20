"""
Run once after downloading a raw dataset:
    python scripts/prepare_data.py
Builds data/processed/{train,validation,test} from data/raw/.
"""
from app.data.preprocessor import build_splits
from app.config import settings

if __name__ == "__main__":
    build_splits(settings.RAW_DATA_DIR, settings.PROCESSED_DATA_DIR)
