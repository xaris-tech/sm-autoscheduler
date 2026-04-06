from fastapi import APIRouter, Depends
from app.core.security import require_admin
from app.core.database import supabase
from uuid import UUID

router = APIRouter(prefix="/availability", tags=["availability"])


@router.get("/crew/{crew_id}")
async def get_crew_availability(crew_id: UUID, admin: dict = Depends(require_admin)):
    result = supabase.table("availability").select("*").eq("crew_member_id", str(crew_id)).execute()
    return result.data


@router.post("/")
async def create_blackout(data: dict, admin: dict = Depends(require_admin)):
    result = supabase.table("availability").insert(data).execute()
    return result.data[0]


@router.delete("/{availability_id}")
async def delete_blackout(availability_id: UUID, admin: dict = Depends(require_admin)):
    result = supabase.table("availability").delete().eq("id", str(availability_id)).execute()
    if not result.data:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Availability record not found")
    return {"message": "Blackout date removed"}
