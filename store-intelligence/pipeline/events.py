import cv2
import json
import uuid
from datetime import datetime

from ultralytics import YOLO
import supervision as sv

VIDEO_PATH = "data/videos/CAM 3.mp4"
OUTPUT_FILE = "data/events.jsonl"

model = YOLO("yolov8n.pt")
tracker = sv.ByteTrack()

cap = cv2.VideoCapture(VIDEO_PATH)

ENTRY_ZONE = {
    "x1": 1200,
    "x2": 1900,
    "y1": 250,
    "y2": 1080
}

seen_tracks = set()

last_seen = {}

frame_number = 0

while True:

    ret, frame = cap.read()

    if not ret:
        break

    frame_number += 1

    result = model(frame, verbose=False)[0]

    detections = sv.Detections.from_ultralytics(result)

    detections = tracker.update_with_detections(
        detections
    )

    # draw entry zone

    cv2.rectangle(
        frame,
        (
            ENTRY_ZONE["x1"],
            ENTRY_ZONE["y1"]
        ),
        (
            ENTRY_ZONE["x2"],
            ENTRY_ZONE["y2"]
        ),
        (0,255,0),
        2
    )

    active_tracks = set()

    if detections.tracker_id is not None:

        for i, track_id in enumerate(
            detections.tracker_id
        ):

            x1, y1, x2, y2 = detections.xyxy[i]

            center_x = int((x1 + x2)/2)
            center_y = int((y1 + y2)/2)

            active_tracks.add(track_id)

            last_seen[track_id] = frame_number

            inside_zone = (
                ENTRY_ZONE["x1"] <= center_x <= ENTRY_ZONE["x2"]
                and
                ENTRY_ZONE["y1"] <= center_y <= ENTRY_ZONE["y2"]
            )

            if (
                inside_zone
                and track_id not in seen_tracks
            ):

                seen_tracks.add(track_id)

                event = {
                    "event_id": str(uuid.uuid4()),
                    "visitor_id": f"VIS_{track_id}",
                    "event_type": "ENTRY",
                    "timestamp": datetime.utcnow().isoformat(),
                    "zone_id": "ENTRY",
                    "confidence": 0.95,
                    "is_staff": False,
                    "store_id": "ST1008"
                }

                print("ENTRY", event)

                with open(
                    OUTPUT_FILE,
                    "a"
                ) as f:

                    f.write(
                        json.dumps(event)
                        + "\n"
                    )

            cv2.rectangle(
                frame,
                (int(x1), int(y1)),
                (int(x2), int(y2)),
                (0,0,255),
                2
            )

            cv2.putText(
                frame,
                f"ID:{track_id}",
                (int(x1), int(y1)-10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0,255,0),
                2
            )

    # EXIT detection

    for track_id in list(seen_tracks):

        if track_id in last_seen:

            if (
                frame_number
                - last_seen[track_id]
            ) > 50:

                event = {
                    "event_id": str(uuid.uuid4()),
                    "visitor_id": f"VIS_{track_id}",
                    "event_type": "EXIT",
                    "timestamp": datetime.utcnow().isoformat(),
                    "zone_id": "ENTRY",
                    "confidence": 0.95,
                    "is_staff": False,
                    "store_id": "ST1008"
                }

                print("EXIT", event)

                with open(
                    OUTPUT_FILE,
                    "a"
                ) as f:

                    f.write(
                        json.dumps(event)
                        + "\n"
                    )

                seen_tracks.remove(track_id)

    cv2.imshow(
        "Store Entry Detection",
        frame
    )

    key = cv2.waitKey(1)

    if key == 27:
        break

cap.release()
cv2.destroyAllWindows()

print("Finished")