"""
Run on Colab (GPU). Save the trained weights to data/models/, then
pull that file down into the local repo before running the API.

Typical Colab flow:
    !git clone <this-repo>
    %cd <repo>
    !pip install -r requirements.txt
    !python scripts/train_model.py
    # then download data/models/*.pt / .h5 via Colab's file panel
    # or push straight to Google Drive with a few lines of drive.mount()
"""
from app.utils.logger import setup_logging, get_logger

setup_logging()
logger = get_logger(__name__)

if __name__ == "__main__":
    logger.info("Starting training run...")
    # project-specific training loop
