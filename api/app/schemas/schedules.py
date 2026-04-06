from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from uuid import UUID
from enum import Enum


class ScheduleStatus(str, Enum):
    draft = "draft"
    published = "published"
    archived = "archived"


class ScheduleBase(BaseModel):
    event_id: UUID
    crew_member_id: UUID
    role: str
    status: ScheduleStatus = ScheduleStatus.draft
    notes: Optional[str] = None


class ScheduleCreate(ScheduleBase):
    pass


class ScheduleUpdate(BaseModel):
    role: Optional[str] = None
    status: Optional[ScheduleStatus] = None
    notes: Optional[str] = None


class Schedule(ScheduleBase):
    id: UUID
    created_by: Optional[UUID] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
