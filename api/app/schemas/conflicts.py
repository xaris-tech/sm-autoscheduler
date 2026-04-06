from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime, date, time
from uuid import UUID
from enum import Enum


class ConflictType(str, Enum):
    rest_window = "rest_window"
    role_mismatch = "role_mismatch"
    availability = "availability"
    double_booking = "double_booking"
    consecutive_limit = "consecutive_limit"


class Conflict(BaseModel):
    type: ConflictType
    schedule_id: Optional[UUID] = None
    crew_member_id: UUID
    event_id: UUID
    message: str
    severity: str = "error"


class ConflictResponse(BaseModel):
    conflicts: List[Conflict]
    is_valid: bool
