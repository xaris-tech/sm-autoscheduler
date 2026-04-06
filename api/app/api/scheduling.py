from fastapi import APIRouter, Depends, HTTPException
from app.core.security import require_admin
from app.core.database import supabase
from app.services.scheduler import generate_schedule
from app.services.conflict_detector import detect_conflicts
from app.schemas.conflicts import ConflictResponse
from typing import Optional
from uuid import UUID

router = APIRouter(prefix="/scheduling", tags=["scheduling"])


@router.post("/generate")
async def generate_monthly_schedule(year: int, month: int, admin: dict = Depends(require_admin)):
    result = generate_schedule(year, month, admin_user_id=admin.get("sub"))
    if result["status"] == "no_events":
        raise HTTPException(status_code=400, detail=result["message"])
    return result


@router.get("/conflicts", response_model=ConflictResponse)
async def check_conflicts(
    schedule_id: Optional[str] = None,
    crew_member_id: Optional[str] = None,
    event_id: Optional[str] = None,
    month: Optional[int] = None,
    year: Optional[int] = None,
    admin: dict = Depends(require_admin),
):
    return detect_conflicts(
        schedule_id=schedule_id,
        crew_member_id=crew_member_id,
        event_id=event_id,
        month=month,
        year=year,
    )


@router.post("/publish/{month_str}")
async def publish_month_schedule(month_str: str, admin: dict = Depends(require_admin)):
    year, month = map(int, month_str.split("-"))
    result = supabase.table("schedules").update({"status": "published"}).eq("status", "draft").execute()
    return {"message": f"Published {len(result.data)} schedule entries for {month_str}"}
