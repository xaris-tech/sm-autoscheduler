from pydantic import BaseModel
from typing import Optional
from datetime import date


class AvailabilityBase(BaseModel):
    crew_member_id: str
    blackout_date: date
    reason: Optional[str] = None


class AvailabilityCreate(AvailabilityBase):
    pass


class Availability(AvailabilityBase):
    id: str
    created_at: str

    class Config:
        from_attributes = True
