from datetime import datetime
from typing import Optional, Any, Dict
from uuid import UUID

from app.core.database import supabase


def log_audit(
    table_name: str,
    record_id: UUID,
    action: str,
    before: Optional[Dict[str, Any]] = None,
    after: Optional[Dict[str, Any]] = None,
    changed_by: Optional[str] = None,
) -> None:
    audit_data = {
        "table_name": table_name,
        "record_id": str(record_id),
        "action": action,
        "before": before,
        "after": after,
        "changed_by": changed_by,
    }
    supabase.table("audit_log").insert(audit_data).execute()
