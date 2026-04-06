import datetime
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.schemas.activity import ActivityCreate, ActivityOut, ScheduleRequest
from app.crud import activity as crud_activity

router = APIRouter(prefix="/activities", tags=["Activities"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=ActivityOut)
def create(activity: ActivityCreate, db: Session = Depends(get_db)):
    return crud_activity.create_activity(db, activity)

@router.get("/", response_model=list[ActivityOut])
def read_all(db: Session = Depends(get_db)):
    return crud_activity.get_activities(db)

# get activity by id
@router.get("/{activity_id}", response_model=ActivityOut)
def read_by_id(activity_id: int, db: Session = Depends(get_db)):
    activity = crud_activity.get_activity_by_id(db, activity_id)
    if not activity:
        return {"message": "Activity not found"}
    return activity

# update activity by id
@router.put("/{activity_id}", response_model=ActivityOut)
def update(activity_id: int, activity: ActivityCreate, db: Session = Depends(get_db)):
    return crud_activity.update_activity(db, activity_id, activity)

# delete activity by id
@router.delete("/{activity_id}", response_model=ActivityOut)
def delete(activity_id: int, db: Session = Depends(get_db)):
    return crud_activity.delete_activity(db, activity_id)

# schedule activity by id
@router.post("/{activity_id}/schedule", response_model=ActivityOut)
def schedule_activity(activity_id: int, request: ScheduleRequest, db: Session = Depends(get_db)):
    return crud_activity.schedule_activity(db, activity_id, request.date)

# delete scheduled date from activity
@router.delete("/{activity_id}/schedule", response_model=ActivityOut)
def unschedule_activity(activity_id: int, date: datetime.datetime = Query(...) , db: Session = Depends(get_db)):
    print(date)
    if not isinstance(date, datetime.datetime):
        raise ValueError("Date must be a valid datetime object")
    return crud_activity.unschedule_activity(db, activity_id, date)