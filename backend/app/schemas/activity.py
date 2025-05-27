from datetime import datetime
from typing import List
from pydantic import BaseModel

class ActivityBase(BaseModel):
    name: str
    description: str | None = None
    no_of_activity: int | None = None 
    duration: int
    no_of_people_per_activity: int
    dates: List[datetime] | None = None
    activity_score: int
    min_no_of_activities: int | None = None
    max_no_of_activities: int | None = None
    type: str  # required field ("curs" or "lab")
    teaching_assistant: str | None = None

class ActivityCreate(ActivityBase):
    pass

class ActivityOut(ActivityBase):
    activity_id: int

    model_config = {
    "from_attributes": True
    }

class ScheduleRequest(BaseModel):
    date: datetime