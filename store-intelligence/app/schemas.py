from pydantic import BaseModel

class EventSchema(BaseModel):
    event_id:str
    visitor_id:str
    event_type:str
    timestamp:str
    zone_id:str | None = None
    confidence:float
    is_staff:bool
    store_id:str

class EventBatch(BaseModel):
    events:list[EventSchema]