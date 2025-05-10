from pydantic import BaseModel

class FormPreferenceBase(BaseModel):
    activity_id: int
    text: str

class FormPreferenceCreate(FormPreferenceBase):
    pass

class FormPreferenceOut(FormPreferenceBase):
    form_preferences_id: int

    model_config = {
        "from_attributes": True
    }