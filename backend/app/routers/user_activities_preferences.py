from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.schemas.user_activity_preferences import UserActivityPreferenceCreate, UserActivityPreferenceOut
from app.crud import user_activity_preferences as crud_up

router = APIRouter(prefix="/user-activity-preferences", tags=["User Activity Preferences"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=UserActivityPreferenceOut)
def create(up: UserActivityPreferenceCreate, db: Session = Depends(get_db)):
    return crud_up.create_user_activity_preference(db, up)