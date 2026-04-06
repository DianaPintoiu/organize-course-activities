import datetime
import pytz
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

# get activity by id
def get_activity_by_id(db: Session, activity_id: int):
    return db.query(Activities).filter(Activities.activity_id == activity_id).first()

# it should update all fields of the activity
def update_activity(db: Session, activity_id: int, activity: ActivityCreate):
    db_activity = db.query(Activities).filter(Activities.activity_id == activity_id).first()
    if not db_activity:
        return None
    for key, value in activity.dict().items():
        setattr(db_activity, key, value)
    db.commit()
    db.refresh(db_activity)
    return db_activity

# delete activity by id
def delete_activity(db: Session, activity_id: int):
    db_activity = db.query(Activities).filter(Activities.activity_id == activity_id).first()
    if not db_activity:
        return None
    db.delete(db_activity)
    db.commit()
    return db_activity

# schedule activity by id. This should be put in the list of activities in the "dates" column.
def schedule_activity(db: Session, activity_id: int, new_date: datetime.datetime):
    db_activity = db.query(Activities).filter(Activities.activity_id == activity_id).first()
    if not db_activity:
        return None
    if db_activity.dates is None:
        db_activity.dates = []
    if new_date not in db_activity.dates:
        db_activity.dates.append(new_date)
    db.commit()
    db.refresh(db_activity)
    return db_activity

# unschedule activity by id. This should remove the date from the list of activities in the "dates" column.
def unschedule_activity(db: Session, activity_id: int, date: datetime.datetime):
    db_activity = db.query(Activities).filter(Activities.activity_id == activity_id).first()
    local_dt = date.astimezone(pytz.timezone("Europe/Bucharest")).replace(tzinfo=None)
    if not db_activity:
        return None
    if db_activity.dates and local_dt in db_activity.dates:
        db_activity.dates.remove(local_dt)
    db.commit()
    db.refresh(db_activity)
    return db_activity