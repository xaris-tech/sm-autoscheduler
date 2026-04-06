from fastapi import APIRouter, HTTPException, Depends
from app.core.database import supabase
from app.schemas.schedules import ScheduleCreate, ScheduleUpdate, Schedule
from app.core.security import require_admin, get_current_user
from app.services.audit import log_audit
from uuid import UUID

router = APIRouter(prefix="/schedules", tags=["schedules"])


@router.get("/", response_model=list[Schedule])
async def list_schedules(admin: dict = Depends(require_admin)):
    result = supabase.table("schedules").select("*").execute()
    return result.data


@router.get("/crew/{crew_id}", response_model=list[Schedule])
async def get_crew_schedule(crew_id: UUID, user: dict = Depends(get_current_user)):
    result = supabase.table("schedules").select("*").eq("crew_member_id", str(crew_id)).execute()
    return result.data


@router.post("/", response_model=Schedule)
async def create_schedule(schedule: ScheduleCreate, admin: dict = Depends(require_admin)):
    data = schedule.model_dump()
    data["created_by"] = admin.get("sub")
    result = supabase.table("schedules").insert(data).execute()
    if result.data:
        log_audit(
            table_name="schedules",
            record_id=UUID(result.data[0]["id"]),
            action="create",
            after=result.data[0],
            changed_by=admin.get("sub"),
        )
    return result.data[0]


@router.put("/{schedule_id}", response_model=Schedule)
async def update_schedule(schedule_id: UUID, schedule: ScheduleUpdate, admin: dict = Depends(require_admin)):
    existing = supabase.table("schedules").select("*").eq("id", str(schedule_id)).execute()
    if not existing.data:
        raise HTTPException(status_code=404, detail="Schedule not found")

    update_data = schedule.model_dump(exclude_unset=True)
    result = supabase.table("schedules").update(update_data).eq("id", str(schedule_id)).execute()
    if result.data:
        log_audit(
            table_name="schedules",
            record_id=schedule_id,
            action="update",
            before=existing.data[0],
            after=result.data[0],
            changed_by=admin.get("sub"),
        )
    return result.data[0]


@router.delete("/{schedule_id}")
async def delete_schedule(schedule_id: UUID, admin: dict = Depends(require_admin)):
    existing = supabase.table("schedules").select("*").eq("id", str(schedule_id)).execute()
    if not existing.data:
        raise HTTPException(status_code=404, detail="Schedule not found")

    result = supabase.table("schedules").delete().eq("id", str(schedule_id)).execute()
    if result.data:
        log_audit(
            table_name="schedules",
            record_id=schedule_id,
            action="delete",
            before=existing.data[0],
            changed_by=admin.get("sub"),
        )
    return {"message": "Schedule deleted"}
