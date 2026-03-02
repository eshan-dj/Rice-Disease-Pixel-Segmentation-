import streamlit as st
import numpy as np
import cv2
import tensorflow as tf
from PIL import Image

IMG_SIZE = 256

# -----------------------------
# Load model
# -----------------------------
@st.cache_resource
def load_my_model():
    model = tf.keras.models.load_model(
        "rice_disease_unet_model.h5",
        compile=False
    )
    return model

model = load_my_model()

# -----------------------------
# Image preprocessing
# -----------------------------
def preprocess_image(image):
    image = np.array(image)
    image = cv2.resize(image, (IMG_SIZE, IMG_SIZE))
    image = image / 255.0
    image = np.expand_dims(image, axis=0)
    return image

# -----------------------------
# Prediction
# -----------------------------
def predict_mask(image):
    pred = model.predict(image)[0]
    mask = (pred > 0.5).astype(np.uint8) * 255
    return mask

# -----------------------------
# Streamlit UI
# -----------------------------
st.title("🌾 Rice Disease Segmentation System")
st.write("Upload a leaf image to detect disease regions.")

uploaded_file = st.file_uploader("Choose an image...", type=["jpg","png","jpeg"])

if uploaded_file is not None:
    image = Image.open(uploaded_file).convert("RGB")
    input_image = preprocess_image(image)
    prediction = predict_mask(input_image)

    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Uploaded Image")
        st.image(image, use_container_width=True)
        
    with col2:
        st.subheader("Predicted Disease Mask")
        st.image(prediction[:,:,0], use_container_width=True)

