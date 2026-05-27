import streamlit as st
from ultralytics import YOLO
import cv2
import tempfile
from PIL import Image
import numpy as np

st.title("🏠 Home - YOLO Detection")

model = YOLO("yolov8n.pt")

option = st.selectbox(
    "Choose Detection Type",
    ["Image Detection", "Video Detection", "Webcam Detection"]
)

# IMAGE DETECTION
if option == "Image Detection":

    uploaded_image = st.file_uploader(
        "Upload Image",
        type=["jpg", "png", "jpeg"]
    )

    if uploaded_image:

        image = Image.open(uploaded_image)

        image_np = np.array(image)

        results = model(image_np)

        annotated_frame = results[0].plot()

        st.image(
            annotated_frame,
            caption="Detected Image",
            use_container_width=True
        )

# VIDEO DETECTION
elif option == "Video Detection":

    uploaded_video = st.file_uploader(
        "Upload Video",
        type=["mp4", "avi", "mov"]
    )

    if uploaded_video:

        temp_file = tempfile.NamedTemporaryFile(delete=False)
        temp_file.write(uploaded_video.read())

        cap = cv2.VideoCapture(temp_file.name)

        stframe = st.empty()

        while cap.isOpened():

            ret, frame = cap.read()

            if not ret:
                break

            results = model(frame)

            annotated_frame = results[0].plot()

            stframe.image(
                annotated_frame,
                channels="BGR",
                use_container_width=True
            )

        cap.release()

# WEBCAM DETECTION
elif option == "Webcam Detection":

    run = st.checkbox("Start Webcam")

    cap = cv2.VideoCapture(0)

    stframe = st.empty()

    while run:

        ret, frame = cap.read()

        if not ret:
            st.error("Webcam not working")
            break

        results = model(frame)

        annotated_frame = results[0].plot()

        stframe.image(
            annotated_frame,
            channels="BGR",
            use_container_width=True
        )

    cap.release()