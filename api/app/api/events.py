from fastapi import APIRouter, HTTPException, Depends
from app.core.database import supabase
from app.schemas.events import EventCreate, EventUpdate, Event
from app.core.security import require_admin
from uuid import UUID

router = APIRouter(prefix="/events", tags=["events"])


@router.get("/", response_model=list[Event])
async def list_events(admin: dict = Depends(require_admin)):
    result = supabase.table("events").select("*").order("date").execute()
    return result.data


@router.get("/{event_id}", response_model=Event)
async def get_event(event_id: UUID, admin: dict = Depends(require_admin)):
    result = supabase.table("events").select("*").eq("id", str(event_id)).execute()
    if not result.data:
        raise HTTPException(status_code=404, detail="Event not found")
    return result.data[0]


@router.post("/", response_model=Event)
async def create_event(event: EventCreate, admin: dict = Depends(require_admin)):
    result = supabase.table("events").insert(event.model_dump()).execute()
    return result.data[0]


@router.put("/{event_id}", response_model=Event)
async def update_event(event_id: UUID, event: EventUpdate, admin: dict = Depends(require_admin)):
    update_data = event.model_dump(exclude_unset=True)
    result = supabase.table("events").update(update_data).eq("id", str(event_id)).execute()
    if not result.data:
        raise HTTPException(status_code=404, detail="Event not found")
    return result.data[0]


@router.delete("/{event_id}")
async def delete_event(event_id: UUID, admin: dict = Depends(require_admin)):
    result = supabase.table("events").delete().eq("id", str(event_id)).execute()
    if not result.data:
        raise HTTPException(status_code=404, detail="Event not found")
    return {"message": "Event deleted"}
