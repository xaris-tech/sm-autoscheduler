from fastapi import APIRouter, HTTPException, Depends
from app.core.database import supabase
from app.schemas.crew import CrewMemberCreate, CrewMemberUpdate, CrewMember
from app.core.security import require_admin
from uuid import UUID

router = APIRouter(prefix="/crew", tags=["crew"])


@router.get("/", response_model=list[CrewMember])
async def list_crew(admin: dict = Depends(require_admin)):
    result = supabase.table("crew_members").select("*").execute()
    return result.data


@router.get("/{crew_id}", response_model=CrewMember)
async def get_crew(crew_id: UUID, admin: dict = Depends(require_admin)):
    result = supabase.table("crew_members").select("*").eq("id", str(crew_id)).execute()
    if not result.data:
        raise HTTPException(status_code=404, detail="Crew member not found")
    return result.data[0]


@router.post("/", response_model=CrewMember)
async def create_crew(crew: CrewMemberCreate, admin: dict = Depends(require_admin)):
    result = supabase.table("crew_members").insert(crew.model_dump()).execute()
    return result.data[0]


@router.put("/{crew_id}", response_model=CrewMember)
async def update_crew(crew_id: UUID, crew: CrewMemberUpdate, admin: dict = Depends(require_admin)):
    update_data = crew.model_dump(exclude_unset=True)
    result = supabase.table("crew_members").update(update_data).eq("id", str(crew_id)).execute()
    if not result.data:
        raise HTTPException(status_code=404, detail="Crew member not found")
    return result.data[0]


@router.delete("/{crew_id}")
async def delete_crew(crew_id: UUID, admin: dict = Depends(require_admin)):
    result = supabase.table("crew_members").delete().eq("id", str(crew_id)).execute()
    if not result.data:
        raise HTTPException(status_code=404, detail="Crew member not found")
    return {"message": "Crew member deleted"}
