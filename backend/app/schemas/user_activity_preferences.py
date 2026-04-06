from pydantic import BaseModel

class UserActivityPreferenceBase(BaseModel):
    user_id: int
    activity_id: int

class UserActivityPreferenceCreate(UserActivityPreferenceBase):
    pass

class UserActivityPreferenceOut(UserActivityPreferenceBase):
    user_preferences_id: int

    model_config = {
    "from_attributes": True
    }