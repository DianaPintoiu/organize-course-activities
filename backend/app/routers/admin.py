# Only used to trigger emails manually
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.scripts.send_reminder_scheduler import send_activity_reminders
from app.models.user import User
from app.utils.auth_utils import get_password_hash
from app.schemas.user import AdminCreate
from fastapi import HTTPException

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



@router.post("/admin/bootstrap")
def create_admin_account(payload: AdminCreate):
    db = SessionLocal()

    existing = db.query(User).filter(User.email == payload.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Admin already exists")

    admin_user = User(
        firstname=payload.firstname,
        lastname=payload.lastname,
        email=payload.email,
        password_hash=get_password_hash(payload.password),
        role="admin",
    )
    db.add(admin_user)
    db.commit()
    return {"message": "Admin created"}
