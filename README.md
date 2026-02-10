# FOR THE RUN CODE 

streamlit run <cv_dashboead.py>




# 1 . overview


This application is a real-time object detection dashboard built using Streamlit for the user interface, OpenCV for camera access and image processing, and YOLOv8 (Ultralytics) for object detection.

The dashboard:

Captures live video from a webcam

Detects objects in real time using YOLOv8

Displays bounding boxes and labels on the video feed

Shows detected objects in a structured table

Displays real-time FPS (Frames Per Second)


# 2.Code Structure Explanation
## 2.1 import liabary for the code 
import cv2
import streamlit as st
import pandas as pd
import time
from ultralytics import YOLO


cv2: Access webcam and draw detections

streamlit: Create web UI

pandas: Display detection data as a table

time: FPS calculation

YOLO: Load and run YOLOv8 model

## 2.2 Streamlit Page Setup
st.set_page_config(page_title="Camera Detection Dashboard", layout="wide")
st.title("Real-Time Object Detection Dashboard")


Sets browser tab title

Enables wide-screen layout

Displays main title

## 2.3 UI Placeholders
col1, col2 = st.columns([2, 1])
image_placeholder = col1.empty()
table_placeholder = col2.empty()
fps_placeholder = st.empty()

Placeholder	Purpose
image_placeholder	Live video display
table_placeholder	Detection results table
fps_placeholder	FPS indicator



## 2.4 Camera Initialization
cap = cv2.VideoCapture(0)


Accesses default webcam (0)

Stops execution if camera is unavailable

if not cap.isOpened():
    st.error("Camera not detected")
    st.stop()

## 2.5 Main Processing Loop
while True:


This loop:

Captures a frame from the camera

Runs YOLO inference

Draws bounding boxes

Updates UI components

## 2.6 YOLO Inference
results = model(frame, conf=0.4)


Runs object detection

Confidence threshold = 0.4

Returns bounding boxes, class IDs, and confidence scores

## 2.7 Detection Parsing & Drawing
for r in results:
    for box in r.boxes:


For each detected object:

Extracts bounding box coordinates

Gets class name and confidence

Draws rectangle and label on frame

Stores detection details in a list

## 2.8 Detection Data Table
detections.append({
    "Class": label,
    "Confidence": round(conf, 2),
    "X1": x1,
    "Y1": y1,
    "X2": x2,
    "Y2": y2
})


Displayed as a Pandas DataFrame in Streamlit:

df = pd.DataFrame(detections)
table_placeholder.dataframe(df, use_container_width=True)

## 2.9 Frame Conversion
frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)


Converts OpenCV BGR format to RGB

Required for correct display in Streamlit

## 2.10 FPS Calculation
fps = 1 / (time.time() - start_time)
fps_placeholder.markdown(f"### FPS: `{fps:.2f}`")


Measures performance per frame

Displays real-time FPS on the dashboard

## 2.11 Resource Cleanup
cap.release()


Releases camera resource when execution ends



# 3 . Output Features

Live object detection
Bounding boxes with class labels
 Confidence scores
 Detection results table
 Real-time FPS monitoring






Interactive Streamlit dashboard

It provides a strong foundation for advanced CV systems and real-world AI applications.
