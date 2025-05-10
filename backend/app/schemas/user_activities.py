from pydantic import BaseModel

class UserActivityBase(BaseModel):
    user_id: int
    activity_id: int

class UserActivityCreate(UserActivityBase):
    pass

class UserActivityOut(UserActivityBase):
    user_activities_id: int

    model_config = {
    "from_attributes": True
    }
