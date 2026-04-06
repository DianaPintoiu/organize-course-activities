from sqlalchemy.orm import Session
from app.models.user_activity_preferences import UserActivityPreferences
from app.schemas.user_activity_preferences import UserActivityPreferenceCreate

def create_user_activity_preference(db: Session, up: UserActivityPreferenceCreate):
    db_up = UserActivityPreferences(**up.dict())
    db.add(db_up)
    db.commit()
    db.refresh(db_up)
    return db_up