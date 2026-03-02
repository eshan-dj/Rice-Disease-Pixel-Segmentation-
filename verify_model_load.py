
import os
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
import tensorflow as tf
import cv2
import numpy as np

print(f"TensorFlow Version: {tf.__version__}")
print(f"OpenCV Version: {cv2.__version__}")
print(f"NumPy Version: {np.__version__}")

try:
    model = tf.keras.models.load_model("rice_disease_unet_model.h5", compile=False)
    print("Model loaded successfully!")
except Exception as e:
    print(f"Failed to load model: {e}")

# Test image processing
try:
    img = np.zeros((256, 256, 3), dtype=np.uint8)
    resized = cv2.resize(img, (128, 128))
    print("OpenCV resize works.")
except Exception as e:
    print(f"OpenCV failed: {e}")
