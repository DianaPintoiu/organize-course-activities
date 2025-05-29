from pydantic import BaseModel
from typing import List

class FormPreferenceIn(BaseModel):
    form_preferences_id: int
    activity_id: int
    text: str

class ActivityPreferenceIn(BaseModel):
    activity_id: int
    activity_score: int

class PreferenceSubmission(BaseModel):
    preferences: List[FormPreferenceIn]
    activities: List[ActivityPreferenceIn]
    preferredPersons: List[int]
    teachingAssistant: int
