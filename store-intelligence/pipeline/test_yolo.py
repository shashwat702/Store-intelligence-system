from ultralytics import YOLO

model = YOLO("yolov8n.pt")

results = model.predict(
    source="data/videos/CAM 3.mp4",
    save=True
)

print("Done")
