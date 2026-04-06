from pydantic import BaseModel
from typing import Optional, Dict, Any
from datetime import date, time, datetime
from uuid import UUID
from enum import Enum


class EventType(str, Enum):
    major = "major"
    minor = "minor"


class EventBase(BaseModel):
    name: str
    date: date
    start_time: time
    end_time: time
    location: str
    type: EventType = EventType.minor
    required_roles: Dict[str, int] = {}
    notes: Optional[str] = None


class EventCreate(EventBase):
    pass


class EventUpdate(BaseModel):
    name: Optional[str] = None
    date: Optional[date] = None
    start_time: Optional[time] = None
    end_time: Optional[time] = None
    location: Optional[str] = None
    type: Optional[EventType] = None
    required_roles: Optional[Dict[str, int]] = None
    notes: Optional[str] = None


class Event(EventBase):
    id: UUID
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
