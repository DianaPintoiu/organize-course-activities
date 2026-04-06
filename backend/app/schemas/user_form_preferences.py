from pydantic import BaseModel

class UserFormPreferenceBase(BaseModel):
    user_id: int
    form_preferences_id: int

class UserFormPreferenceCreate(UserFormPreferenceBase):
    pass

class UserFormPreferenceOut(UserFormPreferenceBase):
    id: int

    model_config = {
        "from_attributes": True
    }
