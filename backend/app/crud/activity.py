from sqlalchemy.orm import Session
from app.models.activity import Activities
from app.schemas.activity import ActivityCreate

def create_activity(db: Session, activity: ActivityCreate):
    db_activity = Activities(**activity.dict())
    db.add(db_activity)
    db.commit()
    db.refresh(db_activity)
    return db_activity

def get_activities(db: Session):
    return db.query(Activities).all()