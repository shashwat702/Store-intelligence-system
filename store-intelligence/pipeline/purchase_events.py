import pandas as pd
import json
import uuid

df = pd.read_csv(
    "data/transactions.csv"
)

with open(
    "data/events.jsonl",
    "a"
) as f:

    for _, row in df.iterrows():

        event = {
            "event_id": str(uuid.uuid4()),
            "visitor_id": f"PURCHASE_{row['invoice_number']}",
            "event_type": "PURCHASE",
            "timestamp":
                f"{row['order_date']}T{row['order_time']}",
            "zone_id": "BILLING",
            "confidence": 1.0,
            "is_staff": False,
            "store_id": row["store_id"]
        }

        f.write(
            json.dumps(event)
            + "\n"
        )

print("Purchase events created")