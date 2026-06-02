import cv2
import json
import uuid
from datetime import datetime

from ultralytics import YOLO
import supervision as sv

model = YOLO("yolov8n.pt")
tracker = sv.ByteTrack()

cap = cv2.VideoCapture(
    "data/videos/CAM 5.mp4"
)

seen = set()

while True:

    ret, frame = cap.read()

    if not ret:
        break

    result = model(frame, verbose=False)[0]

    detections = sv.Detections.from_ultralytics(
        result
    )

    detections = tracker.update_with_detections(
        detections
    )

    if detections.tracker_id is not None:

        for track_id in detections.tracker_id:

            if track_id in seen:
                continue

            seen.add(track_id)

            event = {
                "event_id": str(uuid.uuid4()),
                "visitor_id": f"BILL_{track_id}",
                "event_type": "BILLING_QUEUE_JOIN",
                "timestamp":
                    datetime.utcnow().isoformat(),
                "zone_id": "BILLING",
                "confidence": 0.95,
                "is_staff": False,
                "store_id": "ST1008"
            }

            with open(
                "data/events.jsonl",
                "a"
            ) as f:

                f.write(
                    json.dumps(event)
                    + "\n"
                )

cap.release()

print("Finished")