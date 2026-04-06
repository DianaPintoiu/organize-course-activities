from datetime import datetime
from typing import List
from pydantic import BaseModel
from app.schemas.activity import ActivityOut

class UserActivityBase(BaseModel):
    user_id: int
    activity_id: int
    assigned_date: datetime | None = None

class UserActivityCreate(UserActivityBase):
    pass

class AssignedUser(BaseModel):
    user_id: int
    firstname: str
    lastname: str

class UserActivityOut(UserActivityBase):
    user_activities_id: int
    activity: ActivityOut
    group_members: List[AssignedUser] = []

    model_config = {
    "from_attributes": True
    }
