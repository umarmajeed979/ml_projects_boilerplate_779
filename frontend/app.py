"""
Universal Streamlit frontend shell. Only the upload + results
rendering changes per project -- the request pattern to the FastAPI
backend stays identical.
"""
import streamlit as st
import requests

API_URL = "http://localhost:8000/api/v1/predict"

st.set_page_config(page_title="Project Name", layout="centered")
st.title("Project Name")
st.caption("One-line description")

uploaded = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])

if uploaded:
    st.image(uploaded, caption="Input", use_column_width=True)
    if st.button("Run prediction"):
        with st.spinner("Running inference..."):
            files = {"file": (uploaded.name, uploaded.getvalue(), uploaded.type)}
            response = requests.post(API_URL, files=files)
        if response.ok:
            result = response.json()
            for pred in result["predictions"]:
                st.write(f"**{pred['label']}** — {pred['confidence']:.1%}")
            st.caption(f"Inference: {result['inference_time_ms']} ms")
        else:
            st.error(f"Backend error: {response.text}")
