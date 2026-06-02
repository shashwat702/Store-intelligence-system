from ultralytics import YOLO
import supervision as sv
import cv2

model = YOLO("yolov8n.pt")

tracker = sv.ByteTrack()

cap = cv2.VideoCapture("data/videos/CAM 3.mp4")

while True:

    ret, frame = cap.read()

    if not ret:
        break

    result = model(frame)[0]

    detections = sv.Detections.from_ultralytics(result)

    detections = tracker.update_with_detections(
        detections
    )

    if detections.tracker_id is not None:
        print("Track IDs:", detections.tracker_id)

cap.release()

print("Finished")