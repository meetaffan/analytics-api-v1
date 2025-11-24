from fastapi import APIRouter
from .schemas import EventSchema

router = APIRouter()

@router.get("/")
def get_events():
    return {"message": "List of events"}


@router.get("/{event_id}")
def get_event(event_id:int) -> EventSchema:
    return {"id": event_id}


