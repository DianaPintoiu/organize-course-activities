from typing import List
from pydantic import BaseModel

class UserBase(BaseModel):
    email: str
    firstname: str
    lastname: str
    role: str
    password_hash: str
    preference_person: List[str] | None = None
    teaching_assistant: int | None = None

class UserCreate(UserBase):
    pass

class UserOut(UserBase):
    user_id: int

    model_config = {
    "from_attributes": True
    }

class EmailList(BaseModel):
    emails: List[str]