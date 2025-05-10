from sqlalchemy.orm import Session
from app.models.user_activities import UserActivities
from app.schemas.user_activities import UserActivityCreate

def create_user_activity(db: Session, ua: UserActivityCreate):
    db_ua = UserActivities(**ua.dict())
    db.add(db_ua)
    db.commit()
    db.refresh(db_ua)
    return db_ua