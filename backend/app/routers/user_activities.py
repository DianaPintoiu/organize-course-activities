from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.schemas.user_activities import UserActivityCreate, UserActivityOut
from app.crud import user_activities as crud_ua

router = APIRouter(prefix="/user-activities", tags=["User Activities"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=UserActivityOut)
def create(ua: UserActivityCreate, db: Session = Depends(get_db)):
    return crud_ua.create_user_activity(db, ua)