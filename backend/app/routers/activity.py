from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.schemas.activity import ActivityCreate, ActivityOut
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