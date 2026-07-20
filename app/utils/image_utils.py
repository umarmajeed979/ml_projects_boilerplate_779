"""
Image decode/resize/normalize helpers. The specific target size and
normalization stats change per project (per model backbone) -- keep
those as constants at the top of this file, not scattered in code.
"""
import io
import numpy as np
from PIL import Image

TARGET_SIZE = (224, 224)  # change per project's model input size


def preprocess_image(image_bytes: bytes) -> np.ndarray:
    image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    image = image.resize(TARGET_SIZE)
    array = np.asarray(image, dtype=np.float32) / 255.0
    return array
