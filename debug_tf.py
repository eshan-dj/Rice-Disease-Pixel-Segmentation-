
import tensorflow as tf
print(f"TensorFlow version: {tf.__version__}")
print(f"Has keras attribute: {hasattr(tf, 'keras')}")
try:
    from tensorflow import keras
    print("Successfully imported keras from tensorflow")
except ImportError as e:
    print(f"Failed to import keras from tensorflow: {e}")

try:
    import keras
    print(f"Successfully imported keras directly. Version: {keras.__version__}")
except ImportError as e:
    print(f"Failed to import keras directly: {e}")
