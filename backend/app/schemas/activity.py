from pydantic import BaseModel

class ActivityBase(BaseModel):
    name: str
    description: str | None = None
    no_of_activity: int
    duration: int
    no_of_people_per_activity: int
    dates: str
    activity_score: int
    min_no_of_activities: int
    max_no_of_activities: int

class ActivityCreate(ActivityBase):
    pass

class ActivityOut(ActivityBase):
    activity_id: int

    model_config = {
    "from_attributes": True
    }
