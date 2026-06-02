from fastapi import APIRouter

from app.database import SessionLocal
from app.models import Event

router = APIRouter()


@router.get("/stores/{store_id}/anomalies")
def anomalies(store_id: str):

    db = SessionLocal()

    result = []

    # -------------------------
    # Queue Spike
    # -------------------------

    billing_count = (
        db.query(Event)
        .filter(
            Event.store_id == store_id,
            Event.event_type == "BILLING_QUEUE_JOIN"
        )
        .count()
    )

    if billing_count > 10:

        result.append({
            "type": "QUEUE_SPIKE",
            "severity": "WARN",
            "message":
                "Billing queue is unusually high",
            "suggested_action":
                "Open an additional billing counter"
        })

    # -------------------------
    # Conversion Drop
    # -------------------------

    total_visitors = (
        db.query(Event.visitor_id)
        .filter(
            Event.store_id == store_id,
            Event.event_type == "ENTRY"
        )
        .distinct()
        .count()
    )

    purchase_count = (
        db.query(Event.visitor_id)
        .filter(
            Event.store_id == store_id,
            Event.event_type == "PURCHASE"
        )
        .distinct()
        .count()
    )

    conversion_rate = 0

    if total_visitors > 0:

        conversion_rate = (
            purchase_count
            / total_visitors
        ) * 100

    if (
        total_visitors > 0
        and conversion_rate < 10
    ):

        result.append({
            "type": "CONVERSION_DROP",
            "severity": "WARN",
            "message":
                f"Conversion rate is low ({conversion_rate:.2f}%)",
            "suggested_action":
                "Investigate customer journey and billing experience"
        })

    # -------------------------
    # Dead Zone
    # -------------------------

    zone_visits = (
        db.query(Event)
        .filter(
            Event.store_id == store_id,
            Event.event_type == "ZONE_ENTER"
        )
        .count()
    )

    if zone_visits == 0:

        result.append({
            "type": "DEAD_ZONE",
            "severity": "INFO",
            "message":
                "No customer activity detected in monitored zones",
            "suggested_action":
                "Review product placement and promotions"
        })

    # -------------------------
    # Healthy Store
    # -------------------------

    if len(result) == 0:

        result.append({
            "type": "HEALTHY",
            "severity": "INFO",
            "message":
                "No anomalies detected"
        })

    db.close()

    return {
        "store_id": store_id,
        "anomalies": result
    }