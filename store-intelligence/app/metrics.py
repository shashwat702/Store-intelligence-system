from fastapi import APIRouter
from sqlalchemy import func

from app.database import SessionLocal
from app.models import Event

router = APIRouter()

@router.get("/stores/{store_id}/metrics")
def get_metrics(store_id: str):

    db = SessionLocal()

    total_visitors = (
    db.query(Event.visitor_id)
    .filter(
        Event.store_id == store_id,
        Event.event_type == "ENTRY"
    )
    .distinct()
    .count()
)

    entries = (
        db.query(Event)
        .filter(
            Event.store_id == store_id,
            Event.event_type == "ENTRY"
        )
        .count()
    )

    exits = (
        db.query(Event)
        .filter(
            Event.store_id == store_id,
            Event.event_type == "EXIT"
        )
        .count()
    )

    billing_visitors = (
        db.query(Event.visitor_id)
        .filter(
            Event.store_id == store_id,
            Event.event_type == "BILLING_QUEUE_JOIN"
        )
        .distinct()
        .count()
    )

    conversion_rate = 0

    if total_visitors > 0:
        conversion_rate = round(
            (billing_visitors / total_visitors) * 100,
            2
        )

    return {
        "store_id": store_id,
        "unique_visitors": total_visitors,
        "entries": entries,
        "exits": exits,
        "billing_visitors": billing_visitors,
        "conversion_rate": conversion_rate
    }