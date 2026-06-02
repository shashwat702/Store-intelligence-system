from fastapi import APIRouter
from app.database import SessionLocal
from app.models import Event

router = APIRouter()

@router.get("/stores/{store_id}/funnel")
def get_funnel(store_id: str):

    db = SessionLocal()

    entries = (
        db.query(Event.visitor_id)
        .filter(
            Event.store_id == store_id,
            Event.event_type == "ENTRY"
        )
        .distinct()
        .count()
    )

    zone_visits = (
    db.query(Event.visitor_id)
    .filter(
        Event.store_id == store_id,
        Event.event_type == "ZONE_ENTER"
    )
    .distinct()
    .count()
)

    billing = (
        db.query(Event.visitor_id)
        .filter(
            Event.store_id == store_id,
            Event.event_type == "BILLING_QUEUE_JOIN"
        )
        .distinct()
        .count()
    )

    purchase = billing

    return {
        "entry": entries,
        "zone_visit": zone_visits,
        "billing": billing,
        "purchase": purchase
    }