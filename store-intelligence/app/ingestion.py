from fastapi import APIRouter
from sqlalchemy.orm import Session

from app.schemas import EventBatch
from app.database import SessionLocal
from app.models import Event

router = APIRouter()

@router.post("/events/ingest")
def ingest(batch: EventBatch):

    db: Session = SessionLocal()

    inserted = 0
    duplicates = 0

    for e in batch.events:

        existing = (
            db.query(Event)
            .filter(Event.event_id == e.event_id)
            .first()
        )

        if existing:
            duplicates += 1
            continue

        event = Event(
            event_id=e.event_id,
            visitor_id=e.visitor_id,
            event_type=e.event_type,
            timestamp=e.timestamp,
            zone_id=e.zone_id,
            confidence=e.confidence,
            is_staff=e.is_staff,
            store_id=e.store_id
        )

        db.add(event)
        inserted += 1

    db.commit()

    return {
        "inserted": inserted,
        "duplicates": duplicates
    }