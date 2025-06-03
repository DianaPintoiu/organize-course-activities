# Only used to trigger emails manually
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.scripts.send_reminder_scheduler import send_activity_reminders

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

router = APIRouter()

@router.post("/admin/send-reminders-now")
def trigger_reminders_now(db: Session = Depends(get_db)):
    send_activity_reminders()
    return {"status": "reminders_sent"}