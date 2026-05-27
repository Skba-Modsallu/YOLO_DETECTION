import streamlit as st

st.set_page_config(
    page_title="YOLO Object Detection",
    page_icon="🎯",
    layout="wide"
)

st.title("🎯 YOLO Object Detection System")

st.markdown("""
## Welcome

This project performs:

- Image Detection
- Video Detection
- Webcam Detection
- Real-time Object Detection using YOLOv8

Use the sidebar to navigate.
""")

st.image(
    "https://ultralytics.com/images/yolo-social.jpg",
    use_container_width=True
)