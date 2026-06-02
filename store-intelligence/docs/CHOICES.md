# Engineering Tradeoffs

## Why not train a custom detector?

Challenge prioritizes system design over model training.

Pretrained YOLOv8 provided sufficient accuracy.

## Why not build ReID?

Cross-camera ReID introduces complexity.

For challenge scope, zone-based visitor estimation was chosen.

## Why Event Driven?

Event-driven architecture allows:

 Replayability
 Auditing
 Metric recalculation

without reprocessing video.