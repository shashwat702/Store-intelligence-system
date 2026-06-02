from fastapi import APIRouter
from app.database import SessionLocal
from app.models import Event

router = APIRouter()

@router.get("/stores/{store_id}/heatmap")
def heatmap(store_id: str):

    db = SessionLocal()

    zones = {}

    events = (
        db.query(Event)
        .filter(Event.store_id == store_id)
        .all()
    )

    for e in events:

        if not e.zone_id:
            continue

        if e.zone_id not in zones:
            zones[e.zone_id] = 0

        zones[e.zone_id] += 1

    return {
        "store_id": store_id,
        "zones": zones
    }