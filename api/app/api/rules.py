from fastapi import APIRouter, Depends
from app.core.security import require_admin
from app.core.database import supabase

router = APIRouter(prefix="/rules", tags=["rules"])


@router.get("/")
async def get_rules(admin: dict = Depends(require_admin)):
    result = supabase.table("rules_config").select("*").execute()
    return {item["key"]: item["value"] for item in result.data}


@router.put("/{rule_key}")
async def update_rule(rule_key: str, data: dict, admin: dict = Depends(require_admin)):
    result = supabase.table("rules_config").update({"value": data}).eq("key", rule_key).execute()
    if not result.data:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Rule not found")
    return result.data[0]
