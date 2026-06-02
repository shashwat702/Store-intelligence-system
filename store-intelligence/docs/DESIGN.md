# Design Decisions

## Detection

YOLOv8n chosen for:

 Fast inference
 Lightweight
 Good retail performance

## Tracking

ByteTrack chosen because:

 Works with YOLO detections
 Simple integration
 Stable IDs

## Event Architecture

Events are the source of truth.

ENTRY
EXIT
ZONE_ENTER
ZONE_DWELL
BILLING_QUEUE_JOIN
PURCHASE

All analytics derive from events.

## Storage

SQLite selected because:

- Lightweight
- No external dependency
- Sufficient for challenge scale