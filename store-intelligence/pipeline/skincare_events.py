import cv2
import json
import uuid
from datetime import datetime

from ultralytics import YOLO
import supervision as sv

VIDEO_PATH = "data/videos/CAM 1.mp4"

model = YOLO("yolov8n.pt")
tracker = sv.ByteTrack()

cap = cv2.VideoCapture(VIDEO_PATH)

seen = set()
start_time = {}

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

            # ZONE_ENTER

            if track_id not in seen:

                seen.add(track_id)

                start_time[track_id] = datetime.utcnow()

                event = {
                    "event_id": str(uuid.uuid4()),
                    "visitor_id": f"VIS_{track_id}",
                    "event_type": "ZONE_ENTER",
                    "timestamp": datetime.utcnow().isoformat(),
                    "zone_id": "SKINCARE",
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

            else:

                seconds = (
                    datetime.utcnow()
                    -
                    start_time[track_id]
                ).total_seconds()

                if seconds > 5:

                    event = {
                        "event_id": str(uuid.uuid4()),
                        "visitor_id": f"VIS_{track_id}",
                        "event_type": "ZONE_DWELL",
                        "timestamp": datetime.utcnow().isoformat(),
                        "zone_id": "SKINCARE",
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

                    start_time[track_id] = datetime.utcnow()

cap.release()

print("Finished")