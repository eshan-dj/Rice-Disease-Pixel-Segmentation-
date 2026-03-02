
import tensorflow as tf
try:
    print(f"TensorFlow file: {tf.__file__}")
except AttributeError:
    print("tf has no __file__ attribute")

print(f"Dir(tf): {dir(tf)}")
