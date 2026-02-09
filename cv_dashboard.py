import cv2
import streamlit as st
import pandas as pd
import time
from ultralytics import YOLO

model = YOLO("yolov8n.pt")  

st.set_page_config(page_title="Camera Detection Dashboard", layout="wide")
st.title("Real-Time Object Detection Dashboard")


col1, col2 = st.columns([2, 1])
image_placeholder = col1.empty()
table_placeholder = col2.empty()
fps_placeholder = st.empty()


cap = cv2.VideoCapture(0)

if not cap.isOpened():
    st.error("Camera not detected")
    st.stop()

while True:
    start_time = time.time()

    ret, frame = cap.read()
    
    if not ret:
        st.warning("")
        break

    
    results = model(frame, conf=0.4)

    detections = []
    for r in results:
        for box in r.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            conf = float(box.conf[0])
            cls = int(box.cls[0])
            label = model.names[cls]

            
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0,255,0), 2)
            cv2.putText(frame, f"{label} {conf:.2f}",(x1, y1 - 5),cv2.FONT_HERSHEY_SIMPLEX, 0.5,(0,255,0), 2)

            detections.append({
                "Class": label,
                "Confidence": round(conf, 2),
                "X1": x1,
                "Y1": y1,
                "X2": x2,
                "Y2": y2
            })

    
    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    
    image_placeholder.image(frame, channels="RGB", use_container_width=True)


    if detections:
        df = pd.DataFrame(detections)
        table_placeholder.dataframe(df, use_container_width=True)
    else:
        table_placeholder.info("No objects detected")

    
    fps = 1 / (time.time() - start_time)
    fps_placeholder.markdown(f"### 🚀 FPS: `{fps:.2f}`")

cap.release()
