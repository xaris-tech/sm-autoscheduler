from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import date, time, datetime
from uuid import UUID
from enum import Enum


class CrewStatus(str, Enum):
    active = "active"
    inactive = "inactive"


class LocationPriority(str, Enum):
    main = "main"
    secondary = "secondary"


class CrewMemberBase(BaseModel):
    name: str
    email: str
    phone: Optional[str] = None
    roles: List[str] = []
    location_priority: LocationPriority = LocationPriority.main
    status: CrewStatus = CrewStatus.active


class CrewMemberCreate(CrewMemberBase):
    pass


class CrewMemberUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    roles: Optional[List[str]] = None
    location_priority: Optional[LocationPriority] = None
    status: Optional[CrewStatus] = None


class CrewMember(CrewMemberBase):
    id: UUID
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
